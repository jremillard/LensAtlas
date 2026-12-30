# Lens for reading documents, 1 element with grating, 24.4 mm, f/15.2

- lens: US6349000B1/example-14
- source: US6349000B1
- example: Example 14 in text.md
- type: document scanner lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.4
- f_number: 15.2
- half_field_deg: 25.0
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens by Matsushita that images a line of a page onto a sensor, for a small document
reader. The aperture stands in front. The back face carries a grating that removes most of the color
error of the single lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 77.61 from surface 1.
- Stop: 0.5 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.23 | 5 | 1.524 / 56.7 | element 1, asphere |
| 2 | -7.603 | 38.20704 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.23566E-03 | 6.16012E-04 | 0 | 0 |
| 2 | 0 | 1.17649E-04 | -1.94714E-06 | 0 | 0 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -0.00101651 | -8.95767E-05 | -1.60037E-06 | -2.87796E-09 | -4.48081E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.4 | mm | 0.317 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed half field of 25 degrees does not agree with the printed heights: 25 mm on the page is
  18 degrees from the aperture. One of the two is a misprint; which one is not known.
- The patent describes the grating as a layer without thickness and with an index of 5877 (the
  wavelength 587.7 nm times 10, to imitate a grating at the d line). The path difference between the
  two nearly equal faces is turned into the terms C2, C4 and so on here, and the last of the two
  faces is the base face.
- The two faces differ only in the last printed digit of the radius, so C2 is known to about a
  quarter. The calculated focal length is 24.65 mm; the tolerance is 1.3 %.
- The printed heights are 25 mm on the page and 10.5 mm on the sensor. The object distance is not
  printed; 77.61 mm gives this ratio.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Lens for reading documents, 1 element with grating, 17.2 mm, f/10.4

- lens: US6349000B1/example-16
- source: US6349000B1
- example: Example 16 in text.md
- type: document scanner lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 17.2
- f_number: 10.4
- half_field_deg: 26.35 to 27.7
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

- The object distance from surface 1 changes: see the table.
- Stop: 2.8 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d2 |
|---|---|---|---|---|---|
| 1 | 17.2 | 10.4 | 26.35 | 53.8 | 25.89644 |
| 2 | 17.2 | 10.4 | 27.7 | 65.2 | 24.22926 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.6748 | 2.6 | 1.5298 / 55.7 | element 1, asphere |
| 2 | -5.71451 | d2 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.0611E-03 | 5.32089E-04 | -1.22456E-04 | 8.67146E-06 |
| 2 | 0 | -1.2959E-04 | -7.96763E-06 | -2.04907E-07 | -1.30735E-07 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -0.00179938 | -0.000235234 | 1.19314E-05 | -2.33917E-07 | -4.19108E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.2 | mm | 0.224 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grating as a layer without thickness and with an index of 5877 (the
  wavelength 587.7 nm times 10, to imitate a grating at the d line). The path difference between the
  two nearly equal faces is turned into the terms C2, C4 and so on here, and the last of the two
  faces is the base face.
- The two faces differ only in the last printed digit of the radius, so C2 is known to about a
  quarter. The calculated focal length is 17.14 mm; the tolerance is 1.3 %.
- The page can be at two places, 51.0 and 62.4 mm in front of the aperture, for heights of 25.0 and
  32.5 mm. The object distances are measured from surface 1, 2.8 mm further on.
- The patent prints the field angle as "55.4 to 52.7" without naming the places. The larger one
  belongs to the far place: the heights and distances give half angles of 26.1 and 27.5 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.

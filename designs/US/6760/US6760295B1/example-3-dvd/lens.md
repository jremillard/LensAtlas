# Objective for two kinds of optical discs, with grating plate, DVD, 3.06 mm, NA 0.6

- lens: US6760295B1/example-3-dvd
- source: US6760295B1
- example: Example 3 with the thin cover layer in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 0.8333
- half_field_deg: 1.1
- wavelength_um: 0.657
- reading: AI

## Description

An objective by Asahi (Pentax) from the patent "Optical pick-up" that reads DVD and CD. A plate with
a circular grating corrects the spherical aberration that comes from the different cover layers.
Here with the thin cover layer (0.6 mm) at 657 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those of the working wavelength; the Abbe number is printed for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the design
  wavelength of 657 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.54056 / 55.6 | element 1 |
| 2 | infinity | 0.2 | air | diffractive, asphere |
| 3 | 1.954 | 2.287 | 1.54056 / 55.6 | element 2, asphere |
| 4 | -6.293 | 1.421 | air | asphere |
| 5 | infinity | 0.6 | 1.5797 | cover layer of the disc |
| 6 | infinity | -8.21586e-05 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.2E-03 | 2.3E-04 | 3.8E-05 | 0 | 0 |
| 3 | -0.443 | -8.8E-04 | -1.51E-04 | -8.5E-05 | 3E-07 | -8.02E-06 |
| 4 | 0 | 2.69E-02 | -9.344E-03 | 1.405E-03 | -5.7E-05 | 0 |

Diffractive terms, in mm of light path at 0.657 µm:

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 2 | -0.001729618 | -0.0001242847 | -2.05503E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | Example 3 in text.md |
| image_distance | distance of the paraxial focus behind the cover layer, surface 6 |  | 0 | mm | 0.007 | printed | surface 6 of Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grating works in the first order for both discs. Surface 2 carries its light path; the printed
  function is in wavelengths, here it is in mm for 657 nm.
- The indices of the lenses are those printed for 657 nm; the patent prints no index for the cover
  layer. Here it is 1.5797, polycarbonate.
- The table was read by an AI from the text of the patent and traced before it was taken.

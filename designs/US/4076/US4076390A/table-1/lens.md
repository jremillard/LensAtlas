# Fast lens for a light intensifier or a night viewer, 6 elements, 26.6 mm, f/1.4

- lens: US4076390A/table-1
- source: US4076390A
- example: Table 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.6
- f_number: 1.4
- half_field_deg: 18.69
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Bell &amp; Howell Company from the patent "Objective for optical system". It has 6
elements with spherical surfaces only. The focal length is 26.6 mm at f/1.4, with a half field of
18.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.781 | 3.302 | 1.734 / 51.7 | element 1 |
| 2 | 186.6138 | 0.127 | air |  |
| 3 | 13.98778 | 3.6068 | 1.734 / 51.7 | element 2 |
| 4 | 29.9974 | 1.7272 | air |  |
| 5 | 60.96 | 1.524 | 1.805 / 25.4 | element 3 |
| 6 | 10.3759 | 9.3726 | air |  |
| 7 | 17.78 | 8.2804 | 1.734 / 51.7 | element 4 |
| 8 | -27.178 | 0 | air |  |
| 9 | -27.178 | 2.032 | 1.805 / 25.4 | element 5 |
| 10 | -33.274 | 5.207 | air |  |
| 11 | -14.732 | 1.524 | 1.805 / 25.4 | element 6 |
| 12 | -99.7204 | 1.290981 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.6 | mm | 0.106 | printed | Table 1 in text.md |
| image | paraxial focus from the last surface |  | 1.247 | mm | 0.06 | printed | Table 1 in text.md: S6 = .0491 inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The patent is in inches. All lengths are multiplied by 25.4.
- The signs of the radii in the table do not follow the usual rule: they are minus for every second
  surface up to 6. The words of the text give the shapes: elements 1, 2 and 3 are menisci, element 4
  is biconvex and touches the meniscus 5, element 6 is a meniscus. With the signs used here the
  focal length comes out as 1.0473 inches (printed 1.0471) and the light is sharp.
- The patent gives no place for the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

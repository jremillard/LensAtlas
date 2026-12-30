# Zoom lens, 5 elements, 100 to 279.72 mm, f/3.1 to 4.8

- lens: US6967783B2/embodiment-2
- source: US6967783B2
- example: Embodiment 2 (tables 5 to 7) in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 279.72
- f_number: 3.1 to 4.8
- half_field_deg: 32.2 to 12.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 100 to 279.72 mm at f/3.1 to 4.8, with a half field of 32.2
to 12.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 3.1 | 32.2 | 412.98 | 235.17 |
| 2 | 279.72 | 4.8 | 12.3 | 51.7453 | 422.93 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4185.409 | 29.8 | 1.50842 / 56.7 | element 1, asphere |
| 2 | 81.763 | 85.57 | air | asphere |
| 3 | 163.769 | 32.91 | 1.76181 / 26.6 | element 2 |
| 4 | 216.153 | d4 | air |  |
| 5 | infinity | 19.94 | air | stop |
| 6 | 118.49 | 46.42 | 1.50842 / 56.7 | element 3, asphere |
| 7 | -509.921 | 31.35 | air | asphere |
| 8 | infinity | 16.98 | 1.834 / 37.1 | element 4 |
| 9 | 92.971 | 64.61 | 1.48749 / 70.4 | element 5 |
| 10 | -184.66 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3213135 | 1.155903E-08 | -4.872768E-13 | 6.174349E-18 | 1.443784E-23 |
| 2 | -1.2735398 | 1.613001E-07 | 8.066306E-13 | 5.609367E-19 | 2.241208E-25 |
| 6 | 0.1813229 | -4.08095E-08 | -2.6688E-13 | -5.0528E-17 | 1.286322E-21 |
| 7 | -4.066589 | 6.657373E-08 | 2.052605E-12 | 4.855623E-17 | 2.086729E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 235.17 | mm | 0.006 | printed | Embodiment 2 (tables 5 to 7) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 422.93 | mm | 0.006 | printed | Embodiment 2 (tables 5 to 7) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths 98 and 289.1. The table gives 100.0 and 279.7, with the
  printed image distances. The printed ratios of table 8 (for example the radius of surface 6
  divided by the focal length, 1.185805) also belong to a wide end of 99.9. So the focal lengths
  here are the calculated ones.
- The patent uses a formula in which a sphere has K = 1. The constant K of the table below is that
  number minus 1.
- The printed image distance is said to include a glass plate 12.11 thick, which the table does not
  list.
- The table was read by an AI from the text of the patent and traced before it was taken.

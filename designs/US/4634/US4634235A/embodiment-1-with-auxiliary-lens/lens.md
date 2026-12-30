# Camera lens, 7 elements, 31 mm, f/3.6

- lens: US4634235A/embodiment-1-with-auxiliary-lens
- source: US4634235A
- example: Embodiment 1 with the auxiliary lens in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31
- f_number: 3.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 7 elements with spherical surfaces only. The focal length is 31 mm at
f/3.6, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.076 | 4.7 | 1.7725 / 49.62 | element 1 |
| 2 | 30.453 | 1.04 | air |  |
| 3 | -100.559 | 1.6 | 1.72825 / 28.32 | element 2 |
| 4 | 12.817 | 2.07 | air |  |
| 5 | 34.892 | 2.6 | 1.834 / 37.34 | element 3 |
| 6 | -48.24 | 0.5 | air |  |
| 7 | 43.695 | 1.3 | 1.8061 / 40.74 | element 4 |
| 8 | -67.114 | 0.586 | air |  |
| 9 | -14.836 | 0.9 | 1.5934 / 34.82 | element 5 |
| 10 | 87.979 | 0.124 | air |  |
| 11 | 312.4 | 2.22 | 1.7725 / 49.62 | element 6 |
| 12 | -17.244 | 0.1 | air |  |
| 13 | 40.175 | 1 | 1.5934 / 34.82 | element 7 |
| 14 | 18.415 | 20.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | Embodiment 1 with the auxiliary lens in text.md |
| bf | paraxial focus from the last surface |  | 20.6 | mm | 0.186 | printed | Embodiment 1 with the auxiliary lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of surfaces 3, 6, 8, 9 and 12 are lost in the description; the claim prints them.
- Misprint corrected: the radius of surface 11 is printed as 12.400 in both places and taken as
  312.400. The printed focal length (31.000) and back focus (20.65) then follow; the other
  embodiments have large radii there as well.
- The table was read by an AI from the text of the patent and traced before it was taken.

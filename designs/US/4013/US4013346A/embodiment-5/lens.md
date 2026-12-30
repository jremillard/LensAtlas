# Enlarging lens, 9 elements, 100 mm, f/3.5

- lens: US4013346A/embodiment-5
- source: US4013346A
- example: Embodiment 5 in text.md
- type: enlarging lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

An enlarging lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 11.203 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.791 | 7.908 | 1.6516 / 58.7 | element 1 |
| 2 | 232.55 | 0.659 | air |  |
| 3 | 34.433 | 7.908 | 1.6516 / 58.7 | element 2 |
| 4 | 79.84 | 0.198 | air |  |
| 5 | 45.657 | 6.59 | 1.5687 / 63.2 | element 3 |
| 6 | 82.021 | 2.636 | 1.74 / 31.7 | element 4 |
| 7 | 51.276 | 0.33 | air |  |
| 8 | 31.693 | 2.636 | 1.8074 / 35.4 | element 5 |
| 9 | 19.913 | 22.406 | air |  |
| 10 | -17.122 | 2.636 | 1.7495 / 35.2 | element 6 |
| 11 | -46.428 | 3.954 | 1.6516 / 58.7 | element 7 |
| 12 | -30.653 | 0.198 | air |  |
| 13 | -55.529 | 6.59 | 1.64 / 60.3 | element 8 |
| 14 | -29.462 | 0.198 | air |  |
| 15 | -82.255 | 7.908 | 1.64 / 60.3 | element 9 |
| 16 | -41.944 | 44.47492 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |
| f_I | focal length of surfaces 1 to 9 |  | 102.2 | mm | 0.3 | printed | Embodiment 5 in text.md |
| f_II | focal length of surfaces 10 to 16 |  | 119.6 | mm | 0.3 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of embodiment 5 has lost the index n6 of surface 10. Claim 6 repeats the table and
  prints 1.7495. The focal lengths of the lens and of its two halves then follow.
- Stop: the text says that it is between the front and the rear lens group. The middle of the space
  is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.

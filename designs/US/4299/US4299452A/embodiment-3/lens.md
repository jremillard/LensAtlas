# Zoom lens, 8 elements, 100 to 191.7 mm, f/4.5

- lens: US4299452A/embodiment-3
- source: US4299452A
- example: EMBODIMENT 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 191.7
- f_number: 4.5
- half_field_deg: 31 to 17.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having two movable lens groups". It
has 8 elements with spherical surfaces only. The focal length is 100 to 191.7 mm at f/4.5, with a
half field of 31 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.61 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 31 | 80.75 | 142.6707 |
| 2 | 150 | 4.5 | not given | 28.56 | 183.2698 |
| 3 | 191.7 | 4.5 | 17.4 | 5.86 | 217.1201 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.8231 | 5.56 | 1.65844 / 50.9 | element 1 |
| 2 | 57.3466 | 16 | air |  |
| 3 | -315.5245 | 3.61 | 1.65844 / 50.9 | element 2 |
| 4 | 119.4922 | 12.34 | air |  |
| 5 | 102.9216 | 9.72 | 1.60342 / 38 | element 3 |
| 6 | -923.974 | d6 | air |  |
| 7 | 124.2773 | 7.78 | 1.65844 / 50.9 | element 4 |
| 8 | -861.739 | 0.42 | air |  |
| 9 | 82.2475 | 9.44 | 1.60311 / 60.7 | element 5 |
| 10 | 197.0104 | 7.22 | air |  |
| 11 | 73.5102 | 8.55 | 1.60311 / 60.7 | element 6 |
| 12 | 132.9075 | 3.79 | air |  |
| 13 | -437.221 | 10.34 | 1.80518 / 25.4 | element 7 |
| 14 | 57.8737 | 8.57 | air |  |
| 15 | 618.1303 | 7.5 | 1.63636 / 35.4 | element 8 |
| 16 | -85.2843 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | EMBODIMENT 3 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | EMBODIMENT 3 in text.md |
| f_3 | focal length | position 3 | 191.7 | mm | 0.767 | printed | EMBODIMENT 3 in text.md |
| f_front | focal length of the front group |  | -138.9 |  | .3 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius R8 is printed as 861.739, without a minus sign. Used here: -861.739. With it the focal
  lengths are 100.02 and 191.72 as printed; without it 144 and 334. R8 of the other two embodiments
  is negative too.
- The focal length of the middle position is not printed; 150 is calculated from the middle space.
- The text only says that the diaphragm lies between R10 and R11.
- The table was read by an AI from the text of the patent and traced before it was taken.

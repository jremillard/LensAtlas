# Telephoto lens with image stabilizer, 12 elements, 157 mm, f/2.88

- lens: US6512633B2/embodiment-16
- source: US6512633B2
- example: Embodiment 16, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 157.0
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A fast telephoto lens by Minolta for a 35 mm camera. A lens group inside moves sideways to
compensate the shaking of the hand. 12 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | d15 | d25 |
|---|---|---|---|---|---|
| 1 | 157 | infinity | 2.88 | 20.632 | 38.9928 |
| 2 | not given | 1312.96 | not given | 0.231 | 59.395 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.986 | 7.405 | 1.49310 / 83.58 | element 1 |
| 2 | 815.574 | 0.235 | air |  |
| 3 | 42.864 | 8.093 | 1.49310 / 83.58 | element 2 |
| 4 | 92.729 | 0.267 | air |  |
| 5 | 41.557 | 6.159 | 1.72000 / 52.14 | element 3 |
| 6 | 69.854 | 1.538 | air |  |
| 7 | 87.788 | 4.338 | 1.72100 / 33.40 | element 4 |
| 8 | 26.347 | 20.823 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 215.13 | 3.237 | 1.75520 / 27.51 | element 5 |
| 11 | -44.57 | 2.428 | 1.71060 / 43.25 | element 6 |
| 12 | 80.943 | 5.568 | air |  |
| 13 | -158.608 | 2.428 | 1.58144 / 40.89 | element 7 |
| 14 | 60.171 | 9.088 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 131.255 | 5.129 | 1.48749 / 70.44 | element 8 |
| 17 | -48.379 | 0.1 | air |  |
| 18 | 61.338 | 3.278 | 1.82050 / 45.43 | element 9 |
| 19 | 233.721 | 2.011 | air |  |
| 20 | -67.693 | 1.9 | 1.82050 / 45.43 | element 10 |
| 21 | -3489.184 | 20.821 | air |  |
| 22 | -1757.006 | 1.9 | 1.71736 / 29.42 | element 11 |
| 23 | 87.925 | 13.671 | air |  |
| 24 | 984.204 | 5.591 | 1.69680 / 56.47 | element 12 |
| 25 | -51.759 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 157 | mm | 0.628 | printed | table of embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is a plate with a hole that restricts the light, not the aperture stop.
- The near setting and its object distance are told in the text (1.5 m from the object to the film).
- For compensation of hand shake a part of the second lens group moves sideways. The table gives the
  centered place.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

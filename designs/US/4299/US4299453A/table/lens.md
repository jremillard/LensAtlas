# Zoom lens, 10 elements, 1 to 1.586 mm, f/2.8

- lens: US4299453A/table
- source: US4299453A
- example: the lens table in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.586
- f_number: 2.8
- half_field_deg: 32 to 21
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system with movable diaphragm". It
has 10 elements with spherical surfaces only. The focal length is 1 to 1.586 mm at f/2.8, with a
half field of 32 to 21 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 32 | 1.11562 | 0.03637 | 0.2294 | 1.217116 |
| 2 | 1.586 | 2.8 | 21 | 0.16443 | 0.235 | 0.03077 | 1.614229 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.10896 | 0.06435 | 1.8061 / 25.4 | element 1 |
| 2 | 0.9047 | 0.22807 | air |  |
| 3 | 5.026 | 0.16786 | 1.61293 / 37 | element 2 |
| 4 | -1.73211 | 0.0056 | air |  |
| 5 | -1.89286 | 0.04196 | 1.713 / 53.9 | element 3 |
| 6 | 1.27556 | 0.11095 | air |  |
| 7 | 1.46504 | 0.09792 | 1.71736 / 29.5 | element 4 |
| 8 | 1.86587 | 0.0028 | air |  |
| 9 | 1.30302 | 0.1119 | 1.74077 / 27.8 | element 5 |
| 10 | 2.85805 | d10 | air |  |
| 11 | 26.66649 | 0.08393 | 1.713 / 53.9 | element 6 |
| 12 | -4.38342 | 0.0028 | air |  |
| 13 | 1.59713 | 0.08393 | 1.713 / 53.9 | element 7 |
| 14 | 4.14978 | 0.0028 | air |  |
| 15 | 0.83574 | 0.12589 | 1.713 / 53.9 | element 8 |
| 16 | 4.19642 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -3.2541 | 0.09745 | 1.8061 / 25.4 | element 9 |
| 19 | 0.63899 | 0.19795 | air |  |
| 20 | 1.98222 | 0.10351 | 1.713 / 53.9 | element 10 |
| 21 | -1.20997 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.009 | printed | the lens table in text.md |
| f_2 | focal length | position 2 | 1.586 | mm | 0.009 | printed | the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- The diaphragm moves between the two halves of the rear group while zooming.
- The table was read by an AI from the text of the patent and traced before it was taken.

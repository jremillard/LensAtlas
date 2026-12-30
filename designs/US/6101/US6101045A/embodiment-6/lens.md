# Zoom lens, 7 elements, 38.9 to 111.94 mm, f/3.62 to 9.42

- lens: US6101045A/embodiment-6
- source: US6101045A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 111.94
- f_number: 3.62 to 9.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 38.9 to 111.94 mm at f/3.62 to 9.42. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 38.9 | 3.62 | 4.081 | 12.573 | 9.669172 |
| 2 | 68.01 | 6.04 | 9.883 | 6.352 | 32.04827 |
| 3 | 111.94 | 9.42 | 15.936 | 2.88 | 64.05874 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.058 | 1.513 | 1.7725 / 49.77 | element 1 |
| 2 | -34.58 | 0.388 | air |  |
| 3 | -1117.518 | 4.08 | 1.48749 / 70.44 | element 2 |
| 4 | -22.622 | d4 | air |  |
| 5 | 21.932 | 2.249 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 17.785 | 6.213 | air | asphere |
| 7 | -418.48 | 4.204 | 1.48749 / 70.44 | element 4 |
| 8 | -14.788 | 0.86 | air |  |
| 9 | 107.418 | 1.36 | 1.48749 / 70.44 | element 5 |
| 10 | -272.028 | d10 | air |  |
| 11 | -26.549 | 4.08 | 1.5834 / 30.23 | element 6, asphere |
| 12 | -17.15 | 2.721 | air | asphere |
| 13 | -12.101 | 1.009 | 1.7725 / 49.77 | element 7 |
| 14 | -147.813 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -1.0126723E-04 | 0 | -1.0718036E-06 | 0 | 7.3987697E-10 | 0 | 5.6968173E-11 | 0 | -1.441422E-12 | 0 | 5.8742733E-16 | 0 | 5.1688259E-17 |
| 6 | 0 | 0 | -7.8735391E-05 | 0 | -1.6288561E-06 | 0 | 2.2410632E-08 | 0 | -1.9247309E-10 | 0 | -1.4501733E-12 | 0 | 0 | 0 | 0 |
| 11 | 0 | -3.4470686E-04 | 2.3008151E-04 | -4.0972197E-05 | 4.2710106E-06 | 7.1600003E-08 | -4.2456378E-08 | -3.9633816E-10 | 3.1118291E-10 | 7.2490426E-12 | -1.8483754E-12 | 5.4285163E-16 | 5.7168123E-16 | 8.9417486E-17 | 1.018828E-17 |
| 12 | 0 | -3.2130132E-04 | 1.190451E-04 | -1.2503235E-05 | -2.8083488E-07 | 3.7825719E-08 | 3.8436424E-08 | -6.3265745E-09 | 1.1170748E-10 | 2.8043181E-11 | -1.4326286E-12 | -1.4113636E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 68.01 | mm | 0.272 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 111.94 | mm | 0.448 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not in the table. Surface 7 is used for drawings and ray traces: there
  the light of the field meets best.
- The table was read by an AI from the text of the patent and traced before it was taken.

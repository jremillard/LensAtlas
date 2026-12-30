# Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2

- lens: US5424870A/embodiment-1
- source: US5424870A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 80
- f_number: 3.4 to 6.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 8 aspheric surfaces. The focal length is 36.2 to 80 mm at f/3.4 to 6.2. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d13 | d17 |
|---|---|---|---|---|---|
| 1 | 36.2 | 3.4 | 2.6 | 11.939 | 8.353573 |
| 2 | 55 | 4.5 | 7.289 | 5.466 | 22.52752 |
| 3 | 80 | 6.2 | 9.694 | 1.111 | 41.88574 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.093 | 1.5 | 1.76182 / 26.55 | element 1, asphere |
| 2 | 29.959 | 1 | air | asphere |
| 3 | 16.66 | 3.2 | 1.5168 / 64.2 | element 2 |
| 4 | -416.604 | d4 | air | asphere |
| 5 | -61.801 | 1.093 | 1.801 / 46.54 | element 3, asphere |
| 6 | 18.313 | 1.539 | air |  |
| 7 | 47.466 | 3.492 | 1.71736 / 29.42 | element 4 |
| 8 | -19.665 | 3.795 | air | asphere |
| 9 | 54.207 | 1.695 | 1.7985 / 22.6 | element 5 |
| 10 | 17.721 | 1.492 | air | asphere |
| 11 | 36.824 | 3.974 | 1.51728 / 69.68 | element 6 |
| 12 | -13.659 | 0 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -22.255 | 2.699 | 1.70055 / 30.11 | element 7, asphere |
| 15 | -17.086 | 3.418 | air |  |
| 16 | -12.252 | 1.799 | 1.67 / 57.07 | element 8, asphere |
| 17 | -188.626 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.2885 | 5.2838E-05 | -1.6127E-07 | -9.4636E-11 | 0 | 0 |
| 2 | -6.0746 | 1.0023E-04 | -1.7348E-07 | 9.7667E-10 | 0 | 0 |
| 4 | 0.0166 | -1.05E-05 | -1.058E-07 | -3.2915E-10 | 0 | 0 |
| 5 | 2.8251 | -9.171E-05 | 1.1568E-07 | 3.8759E-09 | 0 | 0 |
| 8 | 5.1569 | 8.5074E-05 | 3.7075E-07 | 2.8854E-08 | 0 | 0 |
| 10 | -1.71455 | 1.0021E-06 | -6.9726E-08 | -7.6029E-10 | 0 | 0 |
| 14 | 0 | 1.8002E-05 | -1.9331E-07 | 7.1173E-09 | -7.5435E-11 | 2.7973E-13 |
| 16 | -0.43494 | -2.4716E-06 | -3.593E-08 | 3.0477E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is called a "light restricting plate" in the text. It is taken as the stop, as in
  embodiment 9.
- Epsilon in the patent is 1 + K. The text prints epsilon = -0.71455 x 10 for surface 10 and 0.56506
  x 10 for surface 16. The power of ten is wrong for both: embodiment 8 has -0.71563 and 0.57611
  there, and with 10 times these values the axis rays miss the focus by 6 to 10 mm instead of 0.3
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

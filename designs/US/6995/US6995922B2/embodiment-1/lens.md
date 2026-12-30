# Zoom lens, 9 elements, 4.024 to 8.3337 mm, f/2.8489 to 3.8306

- lens: US6995922B2/embodiment-1
- source: US6995922B2
- example: Numerical data 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.024 to 8.3337
- f_number: 2.8489 to 3.8306
- half_field_deg: 33.6 to 12.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 6 aspheric surfaces. The focal length is 4.024 to 8.3337 mm
at f/2.8489 to 3.8306, with a half field of 33.6 to 12.8 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.02399 | 2.8489 | 33.6 | 0.99933 | 7.02438 | 6.65081 | 1.22479 | 1.19883 | 1 |
| 2 | 6.47589 | 3.5064 | 21.5 | 3.8447 | 4.18365 | 4.06962 | 3.79651 | 1.20089 | 1 |
| 3 | 10.83793 | 4.3811 | 12.8 | 6.72373 | 1.29993 | 1.2997 | 6.57608 | 1.19879 | 1 |
| 4 | 5.06321 | 3.1431 | not given | 2.42177 | 5.59999 | 5.42883 | 2.45769 | 1.19859 | 1 |
| 5 | 8.33373 | 3.8306 | not given | 5.47994 | 2.54796 | 2.97137 | 4.88282 | 1.20212 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.3888 | 7.7 | 1.84666 / 23.78 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 9.276 | 2.5 | 1.81474 / 37.03 | asphere |
| 4 | -27.0079 | d4 | air |  |
| 5 | -7.5903 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 8.4809 | 0.6 | air | asphere |
| 7 | 15.7026 | 1.6 | 1.84666 / 23.78 |  |
| 8 | -40.5377 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.9882 | 4.0001 | 1.6935 / 53.21 | asphere |
| 11 | -9.7388 | 0.15 | air | asphere |
| 12 | 11.3104 | 2.0743 | 1.56384 / 60.67 |  |
| 13 | -16.6974 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 5.0192 | d14 | air |  |
| 15 | 9.3843 | 1.8 | 1.48749 / 70.23 |  |
| 16 | 187.5375 | d16 | air |  |
| 17 | 9.3972 | 1.6 | 1.68893 / 31.07 |  |
| 18 | 24.2276 | 0.7 | air |  |
| 19 | infinity | 1.4 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3911E-03 | -1.8577E-05 | 2.8434E-07 | 0 |
| 3 | 0 | -6.4429E-04 | 3.6455E-06 | -2.1185E-08 | 0 |
| 5 | 0 | 1.3672E-03 | 8.9594E-06 | -1.6235E-06 | 0 |
| 6 | 0 | 3.6245E-04 | 6.7383E-05 | -5.6459E-06 | 0 |
| 10 | 0 | -7.4708E-04 | -1.5948E-05 | -1.5411E-06 | 0 |
| 11 | 0 | -1.5349E-04 | -1.8657E-05 | -6.1411E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.02399 | mm | 0.0161 | printed | zoom data of numerical data 1 in text.md |
| f_2 | focal length | position 2 | 6.47589 | mm | 0.0259 | printed | zoom data of numerical data 1 in text.md |
| f_3 | focal length | position 3 | 10.83793 | mm | 0.0434 | printed | zoom data of numerical data 1 in text.md |
| f_4 | focal length | position 4 | 5.06321 | mm | 0.0203 | printed | zoom data of numerical data 1 in text.md |
| f_5 | focal length | position 5 | 8.33373 | mm | 0.0333 | printed | zoom data of numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The back distance D22 is printed as 1.0. It is given here as the calculated focus, 0.8997, 0.9050
  and 0.8994, which is what numerical data 11 prints for the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

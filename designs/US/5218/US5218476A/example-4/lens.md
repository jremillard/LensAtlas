# Zoom lens, 12 elements, 28.9 to 77.79 mm, f/4 to 8.3

- lens: US5218476A/example-4
- source: US5218476A
- example: Example 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.79
- f_number: 4 to 8.3
- half_field_deg: 36.4 to 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 28.9 to 77.79 mm at f/4 to 8.3, with a half field of 36.4 to
15.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 4 | 36.4 | 3.1 | 9.24 | 8.25 |
| 2 | 50.09 | 6.2 | 22.9 | 8.44 | 4.67 | 25.44 |
| 3 | 77.79 | 8.3 | 15.3 | 11.86 | 2.28 | 47.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 32.841 | 1.57 | air |  |
| 3 | 33.282 | 5.7 | 1.6968 / 55.5 | element 2 |
| 4 | -47.946 | 0.1 | air |  |
| 5 | 103.144 | 2.24 | 1.6968 / 55.5 | element 3 |
| 6 | -373.767 | d6 | air |  |
| 7 | -24.342 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 10.901 | 3.81 | 1.80518 / 25.4 | element 5 |
| 9 | 186.186 | 1.14 | air |  |
| 10 | -40.665 | 1.4 | 1.49176 / 57.4 | element 6, asphere |
| 11 | -30.995 | 0.35 | air |  |
| 12 | 16.021 | 6.7 | 1.48749 / 70.2 | element 7 |
| 13 | -10.437 | 1.48 | 1.80518 / 25.4 | element 8 |
| 14 | -40.945 | 0.72 | air |  |
| 15 | 233.92 | 2.4 | 1.73077 / 40.5 | element 9 |
| 16 | -16.992 | d16 | air | asphere |
| 17 | -56.187 | 3.1 | 1.80518 / 25.4 | element 10 |
| 18 | -20.665 | 1.46 | air |  |
| 19 | -35.093 | 1.3 | 1.834 / 37.2 | element 11 |
| 20 | 140.537 | 4.35 | air |  |
| 21 | -10.761 | 1.4 | 1.7725 / 49.6 | element 12 |
| 22 | -47.917 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.0610322E-05 | 1.730828E-08 | 1.781947E-09 |
| 16 | 0 | 4.0322927E-05 | 1.458405E-07 | 7.6957961E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.25 | mm | 0.1734 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 50.09 | mm | 0.2 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.44 | mm | 0.30054 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 77.79 | mm | 0.311 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.38 | mm | 0.46674 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 2 is printed as 38.841. Used here: 32.841. It is the only change of one
  digit that gives all three printed focal lengths and image distances; with the printed radius the
  focal lengths are 25.8, 41.5 and 58.4 mm.
- A4 of surface 10 is printed as +0.30610322 x 10^-4 and A8 of surface 16 as -0.76957961 x 10^-9.
  Used here: the signs of examples 2, 3 and 5, which print the same digits. With the printed sign of
  A4 the rays of the edge come up to 5 mm away from the paraxial focus.
- The Abbe number of the lens in front of surface 16 is printed as 4.05. Used here: 40.5, the glass
  of example 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The text says that the stop moves with the second lens group (surfaces 7 to 16) and lies inside it
  or behind it; the place is only drawn.

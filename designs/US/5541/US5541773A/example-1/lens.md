# Zoom lens for a compact camera, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-1
- source: US5541773A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 27.68 to 13.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm film camera. Two groups: the first is positive, the second negative;
zooming changes the one space between them. 5 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 27.68 | 16.4561 | 8.4 |
| 2 | 58.6 | 5.3 | 20.01 | 8.2524 | 27.08 |
| 3 | 87.3 | 8 | 13.84 | 2.3597 | 56.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.9305 | 2.972 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 28.287 | 3.86 | air |  |
| 3 | 182.7288 | 1.492 | 1.80518 / 25.43 | element 2 |
| 4 | 28.9922 | 9.059 | 1.58904 / 53.20 | element 3 |
| 5 | -17.1386 | 1.02 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -34.8961 | 3.8 | 1.51742 / 52.41 | element 4 |
| 8 | -14.0728 | 3.314 | air | asphere |
| 9 | -11.1946 | 1.5 | 1.62041 / 60.27 | element 5, asphere |
| 10 | 603.2023 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7917 | -5.0613E-05 | -2.3409E-07 | -1.8797E-09 | -3.7562E-12 |
| 8 | 0 | 4.6253E-05 | -1.7117E-07 | 3.9666E-09 | -8.8487E-12 |
| 9 | -0.5314 | 3.7011E-05 | -2.5047E-07 | 4.5294E-09 | -1.2636E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.7074 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 1.0548 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 1.5714 | printed | lens table of Example 1 in text.md |
| bf_1 | back focal distance | position 1 | 8.4 | mm | 0.02 | printed | lens table of Example 1 in text.md |
| bf_2 | back focal distance | position 2 | 27.08 | mm | 0.027 | printed | lens table of Example 1 in text.md |
| bf_3 | back focal distance | position 3 | 56.46 | mm | 0.056 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths in the head of the table are the design values; the calculated ones are up to
  1.6 percent off, in most examples alike. The printed back focal distances follow to 0.02 mm, which
  proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

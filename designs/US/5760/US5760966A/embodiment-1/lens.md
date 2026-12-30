# Zoom lens, embodiment 1

- lens: US5760966A/embodiment-1
- source: US5760966A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.53 to 79.65
- f_number: 1.68 to 2.45
- half_field_deg: 35.45 to 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 13 elements and 1
aspheric surface. The focal length is 3.53 to 79.65 mm at f/1.68 to 2.45, with a half field of 35.45
to 1.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.53 | 1.68 | 35.45 | 0.5 | 31.19 | 1.53 | 8.06 | 4.422646 |
| 2 | 14.079 | not given | not given | 18.09 | 13.6 | 4.94 | 4.65 | 4.434883 |
| 3 | 79.65 | 2.45 | 1.55 | 29.74 | 1.95 | 2.14 | 7.45 | 4.45581 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.466 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 31.632 | 5.91 | 1.62299 / 58.1 | element 2 |
| 3 | -307.288 | 0.1 | air |  |
| 4 | 30.39 | 3.6 | 1.62299 / 58.1 | element 3 |
| 5 | 97.91 | d5 | air |  |
| 6 | 150 | 0.62 | 1.72 / 50.3 | element 4 |
| 7 | 8.243 | 2.82 | air |  |
| 8 | -12.211 | 0.61 | 1.72 / 50.3 | element 5 |
| 9 | 7.51 | 2.85 | 1.78471 / 25.7 | element 6 |
| 10 | 88.168 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 24.747 | 3.13 | 1.497 / 81.6 | element 7 |
| 13 | -10.772 | 0.75 | 1.78471 / 25.7 | element 8 |
| 14 | -16.894 | 0.1 | air |  |
| 15 | 15.0438 | 2.6 | 1.58913 / 61.2 | element 9, asphere |
| 16 | -39.581 | d16 | air |  |
| 17 | -33.336 | 0.55 | 1.62041 / 60.3 | element 10 |
| 18 | 14.991 | d18 | air |  |
| 19 | 19.077 | 1.7 | 1.65844 / 50.8 | element 11 |
| 20 | -20.501 | 0.1 | air |  |
| 21 | 18.634 | 0.55 | 1.80609 / 33.3 | element 12 |
| 22 | 6.194 | 0.26 | air |  |
| 23 | 8.15 | 1.98 | 1.56907 / 71.3 | element 13 |
| 24 | -58.253 | 1 | air |  |
| 25 | infinity | 3.69 | 1.51633 / 64 | filter |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -4.946435 | 1.021714E-04 | -1.093433E-06 | -6.955091E-10 | -2.446324E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.53 | mm | 0.0141 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 79.65 | mm | 0.597 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature of the aspheric surface, C. Its radius here is 1/C. The K of the
  formula of the patent is 1 for a sphere, so K here is one less.
- The far focal length comes out 0.4 percent smaller than printed. The near one agrees and the image
  stays in one plane at all positions, so this is taken as rounding of the printed spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.

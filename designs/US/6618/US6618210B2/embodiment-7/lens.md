# Zoom lens, 8 elements, 4.44 to 13.25 mm, f/2.8 to 4.4

- lens: US6618210B2/embodiment-7
- source: US6618210B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.44 to 13.25
- f_number: 2.8 to 4.4
- half_field_deg: 30.6 to 10.85
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 8 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.44 | infinity | 2.8 | 30.6 | 14.48223 | 1.09133 | 1.22483 |
| 2 | 8.78 | infinity | 3.7 | 16.4 | 5.03859 | 3.60873 | 5.77625 |
| 3 | 13.25 | infinity | 4.4 | 10.85 | 1.25406 | 2.32572 | 11.33401 |
| 4 | not given | 100 | not given | not given | 14.48223 | 0.87438 | 1.44178 |
| 5 | not given | 100 | not given | not given | 5.03859 | 2.93141 | 6.45358 |
| 6 | not given | 100 | not given | not given | 1.25406 | 0.10262 | 13.55711 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.7756 | 1.5879 | 1.77250 / 49.60 | element 1, asphere |
| 2 | 5.6681 | 2.5513 | air |  |
| 3 | 20.7456 | 1.2445 | 1.58313 / 59.38 | element 2 |
| 4 | 7.5238 | 1.1886 | air |  |
| 5 | 7.7066 | 2.023 | 1.84666 / 23.78 | element 3 |
| 6 | 11.6504 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 16.0681 | 1 | 1.69350 / 53.21 | element 4 |
| 9 | 47.9698 | 0.2157 | air | asphere |
| 10 | 5.6486 | 1.8679 | 1.74100 / 52.64 | element 5 |
| 11 | -13.4522 | 0.8327 | air |  |
| 12 | -12.9172 | 1.6811 | 1.80518 / 25.42 | element 6 |
| 13 | 6.8167 | 1.3684 | air |  |
| 14 | -41.9906 | 1.5946 | 1.69350 / 53.21 | element 7 |
| 15 | 31.237 | d15 | air | asphere |
| 16 | 8.0174 | 1.8839 | 1.51633 / 64.14 | element 8 |
| 17 | -23.5469 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 1.36 | 1.54771 / 62.84 | filter or cover plate |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.2716E-04 | 3.2199E-07 | 6.6503E-09 |
| 9 | 0 | 3.5003E-04 | 4.0513E-05 | 1.6543E-07 |
| 15 | 0 | 2.1346E-03 | -1.3057E-05 | 2.1992E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.44 | mm | 0.013 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 8.78 | mm | 0.026 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 13.25 | mm | 0.04 | printed | lens table of Embodiment 7 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 7 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 7 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 7 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A6 of surface 15 without its minus sign.
- The patent prints the third aspheric term of surface 15 as "A5". It is A6.
- The patent prints 6.6503E-08 for A8 of surface 1. It is 6.6503E-09: with it the rays of a point at
  the edge of the wide-angle picture meet within 0.04 mm at a height of 2.50 mm, as in all other
  embodiments; as printed they spread over more than 0.4 mm.
- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.009 mm of its
  printed place for a far object. For the object at 100 mm it is off by 0.007, 0.064 and 0.194 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

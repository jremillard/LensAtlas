# Zoom lens for a digital camera, 9 elements, 4.45 to 12.7 mm, f/2.67 to 2.85

- lens: US6452729B2/example-2
- source: US6452729B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.67 to 2.85
- half_field_deg: 38.4 to 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a digital camera. 9 elements, 5 aspheric surfaces. A negative front
group, then groups that move in front of a small image sensor with a cover plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.67 | 38.4 | 12.829 | 1.274 | 1.998 | 1.2007 |
| 2 | 7.8 | 2.74 | 22.9 | 4.984 | 5.149 | 1.556 | 1.2022 |
| 3 | 12.7 | 2.85 | 14.25 | 1 | 10.638 | 0.7 | 1.2056 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.632 | 1.2 | 1.63854 / 55.45 | element 1 |
| 2 | 5.291 | 3.121 | air |  |
| 3 | -50.614 | 0.8 | 1.52200 / 52.20 | element 2, asphere |
| 4 | 8.793 | 1.254 | air | asphere |
| 5 | 13.002 | 1.5 | 1.84666 / 23.78 | element 3 |
| 6 | 47.454 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 9.785 | 1.718 | 1.75450 / 51.57 | element 4 |
| 9 | 90.532 | 0.1 | air |  |
| 10 | 6.759 | 2.391 | 1.75450 / 51.57 | element 5 |
| 11 | -55.645 | 0.01 | air |  |
| 12 | -55.645 | 0.8 | 1.84666 / 23.78 | element 6 |
| 13 | 6.185 | 1.008 | air |  |
| 14 | 11.519 | 1.5 | 1.52200 / 52.20 | element 7 |
| 15 | 47.508 | d15 | air | asphere |
| 16 | -50 | 1 | 1.52200 / 52.20 | element 8, asphere |
| 17 | 54.977 | 0.5 | air | asphere |
| 18 | -37.7 | 1.697 | 1.74330 / 49.22 | element 9 |
| 19 | -8.717 | d19 | air |  |
| 20 | infinity | 2 | 1.51680 / 64.20 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.0044E-04 | -1.6934E-05 | 3.014E-07 |
| 4 | 0 | -1.9783E-04 | -2.4114E-05 | 1.9804E-07 |
| 15 | 0 | 1.6258E-03 | 4.8852E-05 | 2.9045E-06 |
| 16 | 0 | -7.7998E-04 | -6.2254E-05 | 4.8012E-06 |
| 17 | 0 | 4.6037E-04 | -6.4216E-05 | 3.9644E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0508 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.16934E-4 for A6 of surface 3. The minus sign is lost: with it the rays of
  oblique points meet within a few hundredths of a millimeter at all three positions, as printed
  they miss by up to 1 mm. The other examples have a negative value there.
- The patent does not print the distance of the image. The last thickness is calculated: 1.201,
  1.202, 1.206 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

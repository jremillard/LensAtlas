# Zoom lens, 5 elements, 4.758 to 13.024 mm, f/4.18 to 7.1

- lens: US8472125B2/example-1
- source: US8472125B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.758 to 13.024
- f_number: 4.18 to 7.1
- half_field_deg: 38.55 to 19.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 5 elements and 8 aspheric surfaces. The focal length is 4.758 to
13.024 mm at f/4.18 to 7.1, with a half field of 38.55 to 19.27 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3735 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.758 | 4.178 | 38.545 | 5.808 | 0.419 | 0.544 |
| 2 | 9.251 | 5.989 | 19.2725 | 2.191 | 0.752 | 3.797 |
| 3 | 13.024 | 7.1 | 19.2725 | 0.645 | 1.396 | 4.691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.2564 | 0.8 | 1.7725 / 49.62 | element 1 |
| 2 | 3.4235 | d2 | air |  |
| 3 | 4.214 | 1.3261 | 1.53048 / 55.72 | element 2, asphere |
| 4 | -9.7728 | 1.0064 | air | asphere |
| 5 | 5 | 0.747 | air |  |
| 6 | 5.2684 | 1.1454 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -5.2889 | d7 | air | asphere |
| 8 | -5.1285 | 0.9414 | 1.63219 / 23.42 | element 4, asphere |
| 9 | 3.5999 | 2.9803 | air | asphere |
| 10 | 6.5443 | 2.1837 | 1.5834 / 30.22 | element 5, asphere |
| 11 | 52.7254 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.25419E-04 | 5.45142E-04 | -6.38339E-05 | 4.02065E-05 |
| 4 | 0 | 3.64905E-03 | 5.38408E-04 | 1.72305E-05 | 4.2146E-05 |
| 6 | 0 | 1.7793E-04 | -7.62801E-04 | -1.66121E-04 | 1.62754E-05 |
| 7 | 0 | -5.96458E-03 | 4.27884E-04 | -5.95194E-04 | 1.41564E-04 |
| 8 | 0 | -2.15483E-02 | 7.83553E-03 | -2.97686E-03 | 6.641E-04 |
| 9 | 0 | -1.29548E-02 | 7.38953E-03 | -2.14312E-03 | 3.03227E-04 |
| 10 | 0 | -2.46107E-03 | 1.26128E-04 | -5.69914E-06 | 1.99346E-07 |
| 11 | 0 | -1.86201E-03 | -1.4389E-05 | 3.71681E-06 | -7.02703E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.758 | mm | 0.019 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.038 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.545 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.251 | mm | 0.037 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 13.024 | mm | 0.0521 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

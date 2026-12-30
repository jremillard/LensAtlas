# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.65

- lens: US5663836A/embodiment-17
- source: US5663836A
- example: Embodiment 17 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.65
- half_field_deg: 37.65 to 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 4 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.65, with a half field of 37.65 to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints P = 1 + K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.65 | 31.169 | 38.6 |
| 2 | 44.3 | 5.75 | 25.995 | 13.244 | 51.5 |
| 3 | 70 | 7.65 | 17.15 | 1.939 | 71.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.369 | 1.8 | 1.7859 / 44.18 | element 1, asphere |
| 2 | 16.084 | 7.11 | air |  |
| 3 | 32.961 | 3.8 | 1.80518 / 25.43 | element 2 |
| 4 | 84.351 | d4 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 13.648 | 3.24 | 1.497 / 81.61 | element 3, asphere |
| 7 | 39.702 | 0.81 | air |  |
| 8 | 28.979 | 5.03 | 1.58904 / 53.2 | element 4 |
| 9 | -34.558 | 1.5 | 1.78472 / 25.68 | element 5 |
| 10 | 516.174 | 5.19 | air |  |
| 11 | -53.58 | 1.8 | 1.72 / 50.25 | element 6, asphere |
| 12 | 4857.641 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.8586E-06 | -1.7455E-08 | 2.281E-11 |
| 4 | 0 | -4.7697E-06 | -3.6401E-08 | -4.9533E-11 |
| 6 | 0 | -1.9816E-06 | -3.2131E-08 | 4.0585E-10 |
| 11 | 0 | -9.5797E-05 | -4.6194E-07 | -7.605E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 17 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.6 | mm | 0.06 | printed | Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | Embodiment 17 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.5 | mm | 0.06 | printed | Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 17 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.7 | mm | 0.06 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 and A8 of surface 11 are printed as +0.95797 x 10^-4 and +0.76050 x 10^-8. With both negative
  the printed test value of this surface, 11.390 at a height of 5.955, follows, and the lens is
  sharp over the whole picture.
- The first list of aspheric terms is headed "r_2", but the table marks surface 1 as aspheric, and
  the light meets much better so. A printed test value proves it: 52.295 for surface 1 at a height
  of 15.423, which is the departure from the sphere divided by the power of the surface. The terms
  give 52.29.
- A6 of surface 6 is printed as -032131 x 10^-7, without its decimal point.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0065 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.

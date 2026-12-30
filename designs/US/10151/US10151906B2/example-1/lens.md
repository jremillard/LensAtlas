# Projection lens with an image inside, 20 elements, 5.5249 mm, f/1.89

- lens: US10151906B2/example-1
- source: US10151906B2
- example: Example 1, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.5249
- f_number: 1.89
- half_field_deg: 68.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection-type display apparatus, and imaging apparatus". It has 20 elements with 6 aspheric
surfaces. The focal length is 5.5249 mm at f/1.89, with a half field of 68.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 710 from surface 1.
- Stop: 1.42 behind surface 29, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.5746 | 4.5008 | 1.53158 / 55.08 | asphere |
| 2 | -54.408 | 9.4991 | air | asphere |
| 3 | 55.3474 | 2.4991 | 1.83481 / 42.72 |  |
| 4 | 24.0767 | 10.2533 | air |  |
| 5 | infinity | 1.7991 | 1.713 / 53.87 | asphere |
| 6 | 16.0184 | 14.6346 | air |  |
| 7 | -24.5128 | 1.3994 | 1.60311 / 60.64 |  |
| 8 | infinity | 3.9826 | air |  |
| 9 | -66.8335 | 5.8246 | 1.90366 / 31.31 |  |
| 10 | -35.3119 | 2.4991 | air |  |
| 11 | 57.8465 | 4.1218 | 1.90366 / 31.31 |  |
| 12 | -267.3605 | 34.6233 | air |  |
| 13 | 107.9692 | 6.4503 | 1.497 / 81.61 |  |
| 14 | -42.9457 | 0.199 | air |  |
| 15 | 32.3377 | 12.3699 | 1.59282 / 68.62 |  |
| 16 | -28.169 | 1.3507 | 1.80518 / 25.46 |  |
| 17 | 28.169 | 10.7505 | 1.497 / 81.61 |  |
| 18 | -46.6364 | 6.4687 | air |  |
| 19 | 29.9708 | 3.9992 | 1.491 / 57.58 | asphere |
| 20 | 40.5043 | 32.8004 | air | asphere |
| 21 | 326.6305 | 10.4498 | 1.70154 / 41.24 | asphere |
| 22 | -33.4253 | 19.9991 | air |  |
| 23 | 209.1464 | 9.8135 | 1.83481 / 42.72 |  |
| 24 | -31.5502 | 2.0992 | 1.89286 / 20.36 |  |
| 25 | -56.6556 | 11.0009 | air |  |
| 26 | 34.167 | 1.4997 | 1.69895 / 30.13 |  |
| 27 | 17.4857 | 1.7876 | air |  |
| 28 | 30.622 | 3.3355 | 1.7725 / 49.60 |  |
| 29 | 93.4301 | 13.346 | air |  |
| 30 | -15.9721 | 0.999 | 1.80518 / 25.46 |  |
| 31 | 41.1047 | 6.0591 | 1.59282 / 68.62 |  |
| 32 | -26.9557 | 0.1991 | air |  |
| 33 | 1151.369 | 7.5632 | 1.59282 / 68.62 |  |
| 34 | -24.5784 | 6.3283 | air |  |
| 35 | 95.3771 | 5.7573 | 1.89286 / 20.36 |  |
| 36 | -76.711 | 14.0117 | air |  |
| 37 | infinity | 32.3 | 1.51633 / 64.14 | plane plate |
| 38 | infinity | -0.008155074 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.439937803 | 1.123214139E-03 | 1.924617974E-05 | -4.440371203E-06 | 1.839758741E-07 | -2.58318633E-09 | -4.040341821E-11 | 1.85986539E-12 | -1.544548967E-14 | -1.045014496E-16 | -3.613593417E-18 | 1.845868831E-19 | -2.031380828E-21 | 2.166989085E-24 | 5.371533698E-26 |
| 2 | -54.96055503 | 1.396979351E-03 | -1.164422903E-04 | 1.024898023E-05 | -5.240500564E-07 | 1.411921712E-08 | -2.917684458E-10 | 6.260386846E-12 | 7.135256147E-14 | -4.894209992E-15 | -3.629607889E-16 | 2.604977959E-17 | -6.45554104E-19 | 7.408919629E-21 | -3.331392118E-23 |
| 5 | 0 | 0 | 5.59924851E-06 | 0 | -7.151673979E-10 | 0 | 1.092944737E-13 | 0 | -2.52399383E-17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | -55.75802775 | -1.237327217E-04 | 2.809228669E-04 | -1.42837938E-05 | -7.705661125E-06 | 1.225578666E-06 | -7.411692956E-08 | 8.690858761E-10 | 1.947947464E-10 | -2.940432133E-11 | 1.537092689E-12 | 1.860589679E-13 | -2.817544114E-14 | 1.306125165E-15 | -2.106808538E-17 |
| 20 | -4.665864891 | 3.748228938E-04 | -1.447913287E-04 | 3.857355814E-05 | -3.251212029E-07 | -1.586723677E-06 | 2.197641701E-07 | -1.354723857E-09 | -1.770373594E-09 | 9.420329024E-11 | 5.413424061E-12 | -4.940094629E-13 | -9.035486811E-15 | 1.650877004E-15 | -3.868873801E-17 |
| 21 | 0 | 0 | -5.182533356E-06 | 0 | -4.482274241E-10 | 0 | 3.970229457E-13 | 0 | 1.936194201E-16 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5249 | mm | 0.0221 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced at full aperture, the image is sharpest about 0.07 mm behind the paraxial focus, over the
  whole field.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- With the printed numbers the picture is sharpest about 0.07 mm in front of the calculated image
  plane.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.

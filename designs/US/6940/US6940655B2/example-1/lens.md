# Zoom lens, 12 elements, 12.3 to 23.3 mm, f/4.1

- lens: US6940655B2/example-1
- source: US6940655B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 23.3
- f_number: 4.1
- half_field_deg: 51.2 to 32.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super wide-angle zoom lens system". It has 12
elements and 5 aspheric surfaces. The focal length is 12.3 to 23.3 mm at f/4.1, with a half field of
51.2 to 32.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 12.3 | 4.1 | 51.2 | 25.95663 | 37.99664 |
| 2 | 18 | 4.1 | 39.48 | 9.88203 | 48.43207 |
| 3 | 23.3 | 4.1 | 32.45 | 1.99178 | 58.13521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.0922 | 2 | 1.744429 / 49.55 | element 1, asphere |
| 2 | 19.6266 | 16.65 | air | asphere |
| 3 | 242.6225 | 5 | 1.58144 / 40.75 | element 2 |
| 4 | -65.8923 | 1.5 | 1.7725 / 49.61 | element 3 |
| 5 | 16.1 | 0.1 | 1.55389 / 38.09 | element 4 |
| 6 | 16.226 | 4.8 | air | asphere |
| 7 | 23.3293 | 4 | 1.7552 / 27.51 | element 5 |
| 8 | 93.0176 | d8 | air |  |
| 9 | 30.6806 | 0.9 | 1.741 / 52.67 | element 6 |
| 10 | 16.8907 | 3 | 1.54814 / 45.79 | element 7 |
| 11 | -82.9562 | 3.43377 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | -4845.7452 | 9 | 1.49782 / 82.52 | element 8 |
| 14 | -11.9598 | 1.35 | 1.804 / 46.58 | element 9 |
| 15 | -24.9515 | 6.95 | air |  |
| 16 | 774.8986 | 0.9 | 1.8044 / 39.59 | element 10 |
| 17 | 20.0882 | 6.5 | 1.49782 / 82.52 | element 11 |
| 18 | -15.3138 | 1 | air |  |
| 19 | -19.8294 | 2 | 1.60602 / 57.44 | element 12, asphere |
| 20 | -23.8261 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -14.9624 | 0 | 7.0386E-07 | 1.2342E-10 | 2.3507E-13 | 4.7875E-16 | 1.3662E-19 | 0 |
| 2 | -1.6055 | 2.6968E-05 | -4.777E-06 | -3.1245E-09 | 1.2368E-12 | 3.3971E-15 | 1.6057E-17 | 4.1171E-21 |
| 6 | -0.6586 | 2.5582E-05 | 3.6794E-05 | -6.9701E-08 | 7.1618E-10 | -3.182E-12 | 1.9011E-17 | 3.2012E-18 |
| 19 | 0.4732 | 3.7935E-06 | -3.8764E-06 | -6.0202E-08 | -9.0241E-10 | -1.9062E-12 | 0 | 0 |
| 20 | -0.3597 | -8.1158E-07 | -1.9195E-06 | -7.6231E-08 | -3.7054E-10 | -4.0392E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.99664 | mm | 0.152 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.43207 | mm | 0.194 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.13521 | mm | 0.233 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006940655_Example01_Tale68.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.

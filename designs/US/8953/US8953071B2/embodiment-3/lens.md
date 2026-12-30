# Camera lens for a curved image sensor, 36.11 mm, f/2.26

- lens: US8953071B2/embodiment-3
- source: US8953071B2
- example: Embodiment 3, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.11
- f_number: 2.26
- half_field_deg: 31.64
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for an image sensor that is curved like a bowl, with a radius of 85 mm. The
curved image lets the lens do with few elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.64 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -85, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.844 | 3.5 | 1.72903 / 54.041 | element 1, asphere |
| 2 | 76.246 | 0.85 | air | asphere |
| 3 | 61.88 | 1.85 | 1.68893 / 31.161 | element 2, asphere |
| 4 | 19.396 | 3.6 | air | asphere |
| 5 | infinity | 3.6 | air | stop |
| 6 | -59.316 | 1.2 | 1.75211 / 25.048 | element 3 |
| 7 | 113.28 | 4.85 | 1.77250 / 49.467 | element 4 |
| 8 | -23.018 | 22.71 | air | asphere |
| 9 | infinity | 0.8 | 1.51680 / 64.200 | filter |
| 10 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.53793E-05 | -2.32407E-07 | 3.4895E-10 | 0 |
| 2 | 0 | -1.72633E-05 | -6.7379E-08 | 1.11212E-10 | 0 |
| 3 | 0 | 1.82811E-04 | -1.42255E-06 | 2.58381E-09 | 0 |
| 4 | 0 | 2.40327E-04 | -1.25399E-06 | -3.0309E-09 | 0 |
| 8 | 0 | -3.45052E-06 | -8.33716E-08 | 8.30287E-10 | -6.34646E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.11 | mm | 0.144 | printed | table 8 |
| bf | paraxial image distance from the last surface |  | 3.8 | mm | 0.025 | printed | table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

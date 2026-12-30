# Zoom lens for a digital camera, 6 elements, 7.2 to 20.9 mm, f/3.79 to 5.77

- lens: US6025961A/embodiment-13
- source: US6025961A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.9
- f_number: 3.79 to 5.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a small image sensor. Two groups: the first is negative, the second
positive; both move. 6 elements, 4 aspheric surfaces.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 7.2 | 3.79 | 22.976 | 3 | 8.6618 |
| 2 | 12.3 | 4.52 | 9.797 | 7.918 | 8.6621 |
| 3 | 20.9 | 5.77 | 2.056 | 16.289 | 8.6547 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.848 | 1.001 | 1.78100 / 44.55 | element 1 |
| 2 | 8.22 | 3.36 | air |  |
| 3 | 24.413 | 1.001 | 1.77250 / 49.77 | element 2 |
| 4 | 8.035 | 1.96 | air |  |
| 5 | 17.206 | 2.59 | 1.84506 / 23.66 | element 3, asphere |
| 6 | 50.391 | d6 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.714 | 3.151 | 1.48749 / 70.44 | element 4 |
| 9 | -90.945 | 2.171 | air |  |
| 10 | -38.413 | 2.021 | 1.84506 / 23.66 | element 5, asphere |
| 11 | 33.049 | 1.061 | air | asphere |
| 12 | 65.472 | 2.201 | 1.51823 / 58.96 | element 6 |
| 13 | -16.002 | d13 | air |  |
| 14 | infinity | 4 | 1.51680 / 64.20 | filter or cover plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -3.3852E-05 | -7.8693E-06 | 6.5401E-07 | -1.4836E-08 | 5.6198E-11 |
| 6 | 0 | -1.7967E-04 | -1.3292E-05 | 1.0738E-06 | -3.4418E-08 | 3.4191E-10 |
| 10 | 0 | -4.8194E-04 | 6.8718E-06 | -2.437E-07 | -4.9237E-10 | -8.8829E-13 |
| 11 | 0 | 1.1119E-04 | 1.5629E-05 | 1.0481E-07 | 3.8919E-11 | -5.0038E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.059 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.1009 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.1714 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The power of ten of A8 of surface 11 is garbled in the text ("0.10481 x 10 to 6"). It is
  0.10481E-6: with it the axis is sharp at full aperture.
- The patent does not print the distance of the image. The last thickness is calculated: 8.662,
  8.662, 8.655 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

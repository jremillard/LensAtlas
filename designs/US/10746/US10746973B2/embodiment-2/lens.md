# Camera lens for visible and infrared light, 6 elements, 2.53 mm, f/1.8

- lens: US10746973B2/embodiment-2
- source: US10746973B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 1.8
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for visible and infrared light from the patent "Optical image capturing system having
six lenses, visible light image plane, and infrared light image plane" by ABILITY OPTO-ELECTRONICS
TECHNOLOGY CO. LTD.. It has 6 lens elements. A "fisheye" that looks slightly backwards, 100 degrees
to each side. A plate in front of the image blocks infrared light.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.3992126 | 5.031 | 2.001/29.13 | glass, asphere |
| 2 | 5.496816331 | 4.365 | air | asphere |
| 3 | -90.56838621 | 8 | 2.002/19.32 | glass, asphere |
| 4 | -78.43219208 | 0.367 | air | asphere |
| 5 | infinity | 0.252 | air | stop |
| 6 | -148.6875885 | 3.224 | 1.497/81.56 | glass, asphere |
| 7 | -3.981801275 | 0.2 | air | asphere |
| 8 | -198.1229131 | 3.515 | 1.497/81.56 | glass, asphere |
| 9 | -9.91686171 | 0.2 | air | asphere |
| 10 | 46.02872933 | 3.038 | 1.497/81.56 | glass, asphere |
| 11 | -4.923844385 | 0.2 | air | asphere |
| 12 | 31.97529834 | 2.266 | 2.002/19.32 | glass, asphere |
| 13 | 5.688582611 | 0.759 | air | asphere |
| 14 | infinity | 1 | 1.517/64.13 | plane-parallel plate |
| 15 | infinity | 0.999 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.554632E-05 | 0 | 0 |
| 2 | 0 | -1.116511E-03 | 0 | 0 |
| 3 | 0 | -3.281717E-04 | 7.431375E-06 | 0 |
| 4 | 0 | 1.013007E-03 | 3.5697E-05 | 0 |
| 6 | 0 | -2.319147E-03 | -2.312258E-05 | 0 |
| 7 | 0 | 2.551578E-03 | -3.432703E-06 | 0 |
| 8 | 0 | 5.494284E-04 | -4.447697E-06 | 0 |
| 9 | 0 | -2.215066E-03 | 4.178355E-05 | 0 |
| 10 | 0 | 2.071182E-03 | -5.813936E-05 | 0 |
| 11 | 0 | 7.920742E-03 | -1.125644E-04 | 0 |
| 12 | 0 | -2.86503E-03 | 6.567843E-06 | -5.897881E-09 |
| 13 | 0 | -4.059E-03 | -1.79E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 100 deg | 5 | mm | 0.1 | printed | data of Embodiment 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Surface 13: the table repeats the aspheric terms of surface 9 there (A4 -2.215066E-03, A6
  4.178355E-05). That does not fit the numbers the patent gives for this surface: a flat point of
  the profile at the height 3.58499 mm (HVT62), an inflection at 2.0648 mm (HIF621) and a sagitta of
  0.3128 mm there (SGI621). Two terms calculated from HVT62 and SGI621, A4 = -4.059E-03 and A6 =
  -1.79E-05, also give the inflection at 2.0648 mm, and then the chief ray at 100 degrees meets the
  image at the printed 5.0 mm. These calculated terms are used; they are good to about three digits.
- The same lens is also meant for infrared light of 850 nm. The image plane for it is not given in
  the lens table.
- The patent prints the index without a wavelength; 1.517/64.13 and 1.497/81.56 are the values at
  the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Miniature camera lens, 7 elements, 4.805 mm, f/1.64

- lens: US12481130B2/embodiment-2
- source: US12481130B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.805
- f_number: 1.64
- half_field_deg: 39.1
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.805 mm at f/1.64, with a half
field of 39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.615 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.975 | 0.854 | 1.545 / 55.81 | element 1, asphere |
| 2 | 10.238 | 0.057 | air | asphere |
| 3 | 3.868 | 0.24 | 1.67 / 19.39 | element 2, asphere |
| 4 | 2.36 | 0.364 | air | asphere |
| 5 | 8.075 | 0.24 | 1.67 / 19.39 | element 3, asphere |
| 6 | 8.485 | 0.245 | air | asphere |
| 7 | 13.036 | 0.649 | 1.545 / 55.81 | element 4, asphere |
| 8 | 11.05 | 0.119 | air | asphere |
| 9 | 9.294 | 0.4 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 4.413 | 0.175 | air | asphere |
| 11 | 2.541 | 0.684 | 1.545 / 55.81 | element 6, asphere |
| 12 | -6.324 | 0.546 | air | asphere |
| 13 | -7.781 | 0.39 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 2.362 | 0.204 | air | asphere |
| 15 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 16 | infinity | 0.503 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.9154E-04 | 6.8057E-03 | -1.6688E-02 | 2.1107E-02 | -1.4116E-02 | 4.8464E-03 | -6.9232E-04 |
| 2 | 0 | -1.0382E-01 | 2.5401E-01 | -3.8342E-01 | 3.859E-01 | -2.561E-01 | 1.0652E-01 | -2.5027E-02 |
| 3 | 0 | -1.5536E-01 | 3.1151E-01 | -4.2831E-01 | 4.1583E-01 | -2.7718E-01 | 1.2093E-01 | -3.0818E-02 |
| 4 | 0 | -7.652E-02 | 1.274E-01 | -1.0128E-01 | 4.9266E-03 | 9.1328E-02 | -9.524E-02 | 4.3273E-02 |
| 5 | 0 | -3.9623E-02 | 4.0987E-03 | 4.2908E-02 | -1.3588E-01 | 2.0544E-01 | -1.7796E-01 | 8.4899E-02 |
| 6 | 0 | -4.0363E-02 | -3.1864E-02 | 2.2184E-01 | -5.9523E-01 | 9.0854E-01 | -8.3436E-01 | 4.5268E-01 |
| 7 | 0 | -5.539E-02 | 8.6517E-02 | -3.0371E-01 | 6.3581E-01 | -8.6685E-01 | 7.5373E-01 | -4.0635E-01 |
| 8 | 0 | -2.0711E-01 | 2.6492E-01 | -3.6363E-01 | 3.049E-01 | -1.7332E-01 | 6.6895E-02 | -1.5351E-02 |
| 9 | 0 | -3.507E-01 | 4.425E-01 | -4.3381E-01 | 2.5531E-01 | -7.9229E-02 | 9.8569E-03 | 8.0548E-04 |
| 10 | 0 | -3.8042E-01 | 3.9123E-01 | -3.1738E-01 | 1.9458E-01 | -8.2886E-02 | 2.3579E-02 | -4.2571E-03 |
| 11 | -0.03456 | -1.4006E-01 | 6.3158E-02 | -9.5825E-03 | -1.9454E-02 | 1.6315E-02 | -6.5941E-03 | 1.49E-03 |
| 12 | 0 | 1.0926E-01 | -1.0407E-01 | 6.5787E-02 | -2.9437E-02 | 8.4705E-03 | -1.4948E-03 | 1.5567E-04 |
| 13 | 0 | -9.9259E-02 | -4.5583E-03 | 1.85E-02 | -5.4005E-03 | 6.7018E-04 | -2.9734E-05 | -1.3953E-06 |
| 14 | -0.52244 | -1.4494E-01 | 5.0498E-02 | -1.5275E-02 | 3.3964E-03 | -4.8683E-04 | 3.9362E-05 | -1.3712E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 2.5196E-03 | 0 |
| 3 | 3.4639E-03 | 0 |
| 4 | -7.3379E-03 | 0 |
| 5 | -1.6786E-02 | 0 |
| 6 | -1.3108E-01 | 1.5328E-02 |
| 7 | 1.2357E-01 | -1.6022E-02 |
| 8 | 1.3682E-03 | 6.3021E-05 |
| 9 | -3.6277E-04 | 3.0828E-05 |
| 10 | 4.3877E-04 | -1.9557E-05 |
| 11 | -1.727E-04 | 7.7632E-06 |
| 12 | -8.7536E-06 | 2.0396E-07 |
| 13 | 1.9041E-07 | -5.424E-09 |
| 14 | -9.008E-09 | 1.2737E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.805 | mm | 0.0192 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_12 of surface 8 is printed -1.7332E-41. It is read as -1.7332E-01: a free fit of this one number
  gives -0.1733, and the spot shrinks from 1 mm to 7 µm.
- Damaged numbers of the aspheric table in the text, read as they must be: surface 12, "8.470.5E-03"
  as 0.0084705.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Miniature camera lens, 7 elements, 2.462 mm

- lens: US12222583B2/embodiment-1
- source: US12222583B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.462
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 11 aspheric surfaces. The focal length is 2.462 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.864 | 0.8 | 1.6779 / 55.52 | element 1 |
| 2 | 2.77 | 2.612 | air |  |
| 3 | -5.749 | 1.62 | 2.18 / 33 | element 2, asphere |
| 4 | -4.458 | 1.525 | air | asphere |
| 5 | 2.865 | 0.693 | 1.5357 / 85.82 | element 3, asphere |
| 6 | -4.113 | 0.184 | air | asphere |
| 7 | 19.457 | 0.36 | 1.661 / 20.53 | element 4, asphere |
| 8 | 4.556 | 0.347 | air | asphere |
| 9 | -8.735 | 0.35 | 1.661 / 20.53 | element 5, asphere |
| 10 | -15.653 | 0.133 | air | asphere |
| 11 | 24.191 | 1.83 | 1.5444 / 55.82 | element 6, asphere |
| 12 | -4.887 | 0.5 | air | asphere |
| 13 | 10.745 | 0.46 | 1.661 / 20.53 | element 7, asphere |
| 14 | 2.825 | 0.2 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.544 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -16.081 | -1.1705E-02 | 9.5212E-04 | 2.476E-04 | -2.9925E-04 | 1.3727E-04 |
| 4 | -6.4926 | -4.5585E-03 | -4.9969E-04 | 5.847E-04 | -3.0448E-04 | 9.8379E-05 |
| 5 | 1.2641 | 1.8272E-02 | -1.2094E-02 | 1.4832E-02 | -1.3823E-02 | 8.5351E-04 |
| 6 | 2.0211 | 7.8013E-02 | -9.3693E-02 | 8.676E-02 | -3.9478E-02 | -5.5784E-03 |
| 7 | 90 | 2.7065E-02 | -9.0892E-02 | 7.2353E-02 | 1.3981E-02 | -4.6181E-02 |
| 8 | -3.0351 | -2.0722E-02 | -2.8754E-02 | 4.2497E-02 | -6.0865E-03 | -2.3848E-03 |
| 9 | 42.579 | 1.3497E-02 | 1.1888E-02 | 2.7003E-02 | -5.6155E-02 | 4.3959E-02 |
| 10 | 66.879 | 1.3469E-02 | 5.0809E-02 | 3.0233E-03 | -4.782E-02 | 3.7884E-02 |
| 11 | 43.916 | -2.8462E-02 | 5.6888E-02 | -4.1005E-02 | 1.5551E-02 | -3.3414E-03 |
| 12 | -4.5591 | -3.2137E-02 | 2.6309E-02 | -7.0168E-03 | 1.0626E-03 | -1.1148E-04 |
| 13 | 8.9434 | -1.6272E-01 | 8.0853E-02 | -2.3476E-02 | 4.4676E-03 | -5.6673E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.462 | mm | 0.00985 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

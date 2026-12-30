# Miniature camera lens, 7 elements, 2.462 mm, f/2.8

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
- f_number: 2.8
- half_field_deg: 79
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 12 aspheric surfaces. The focal length is 2.462 mm at f/2.8, with a half field of
79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.495 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79 degrees.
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
| 14 | 2.825 | 0.2 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.544 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -16.081 | -1.1705E-02 | 9.5212E-04 | 2.476E-04 | -2.9925E-04 | 1.3727E-04 | -3.8703E-05 | 6.6758E-06 |
| 4 | -6.4926 | -4.5585E-03 | -4.9969E-04 | 5.847E-04 | -3.0448E-04 | 9.8379E-05 | -2.0629E-05 | 2.7439E-06 |
| 5 | 1.2641 | 1.8272E-02 | -1.2094E-02 | 1.4832E-02 | -1.3823E-02 | 8.5351E-04 | 1.5605E-03 | -2.7332E-04 |
| 6 | 2.0211 | 7.8013E-02 | -9.3693E-02 | 8.676E-02 | -3.9478E-02 | -5.5784E-03 | 6.9812E-03 | -1.1229E-03 |
| 7 | 90 | 2.7065E-02 | -9.0892E-02 | 7.2353E-02 | 1.3981E-02 | -4.6181E-02 | 2.0215E-02 | -9.2281E-04 |
| 8 | -3.0351 | -2.0722E-02 | -2.8754E-02 | 4.2497E-02 | -6.0865E-03 | -2.3848E-03 | 2.576E-04 | 6.7348E-05 |
| 9 | 42.579 | 1.3497E-02 | 1.1888E-02 | 2.7003E-02 | -5.6155E-02 | 4.3959E-02 | -1.8683E-02 | 4.5067E-03 |
| 10 | 66.879 | 1.3469E-02 | 5.0809E-02 | 3.0233E-03 | -4.782E-02 | 3.7884E-02 | -1.4794E-02 | 3.2398E-03 |
| 11 | 43.916 | -2.8462E-02 | 5.6888E-02 | -4.1005E-02 | 1.5551E-02 | -3.3414E-03 | 4.0352E-04 | -2.552E-05 |
| 12 | -4.5591 | -3.2137E-02 | 2.6309E-02 | -7.0168E-03 | 1.0626E-03 | -1.1148E-04 | 9.2168E-06 | -5.8171E-07 |
| 13 | 8.9434 | -1.6272E-01 | 8.0853E-02 | -2.3476E-02 | 4.4676E-03 | -5.6673E-04 | 4.7214E-05 | -2.4632E-06 |
| 14 | -17.497 | -6.2812E-02 | 2.4942E-02 | -6.1841E-03 | 1.0154E-03 | -1.1235E-04 | 8.1603E-06 | -3.652E-07 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -6.3489E-07 | 2.5409E-08 |
| 4 | -2.0971E-07 | 6.9884E-09 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -1.2753E-03 | 2.2739E-04 |
| 8 | 1.9419E-05 | -5.4964E-06 |
| 9 | -5.8182E-04 | 3.1318E-05 |
| 10 | -3.7913E-04 | 1.8404E-05 |
| 11 | 6.454E-07 | 1.2849E-09 |
| 12 | 2.215E-08 | -3.4693E-10 |
| 13 | 7.2171E-08 | -8.9321E-10 |
| 14 | 9.0007E-09 | -9.2811E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.462 | mm | 0.00985 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -6.527 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

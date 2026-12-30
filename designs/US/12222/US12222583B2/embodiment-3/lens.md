# Miniature camera lens, 7 elements, 2.462 mm, f/2.64

- lens: US12222583B2/embodiment-3
- source: US12222583B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.462
- f_number: 2.64
- half_field_deg: 78.5
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 12 aspheric surfaces. The focal length is 2.462 mm at f/2.64, with a half field
of 78.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.589 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.759 | 0.8 | 1.918 / 44.52 | element 1 |
| 2 | 2.763 | 2.702 | air |  |
| 3 | -8.849 | 1.62 | 1.88 / 33 | element 2, asphere |
| 4 | -4.109 | 1.417 | air | asphere |
| 5 | 2.777 | 0.583 | 1.5357 / 67.34 | element 3, asphere |
| 6 | -4.026 | 0.05 | air | asphere |
| 7 | 7.325 | 0.36 | 1.661 / 20.53 | element 4, asphere |
| 8 | 2.654 | 0.843 | air | asphere |
| 9 | -11.024 | 0.35 | 1.661 / 20.53 | element 5, asphere |
| 10 | -25.19 | 0.212 | air | asphere |
| 11 | 12.097 | 1.076 | 1.5444 / 55.82 | element 6, asphere |
| 12 | -4.744 | 0.5 | air | asphere |
| 13 | -285.833 | 0.46 | 1.661 / 20.53 | element 7, asphere |
| 14 | 3.428 | 0.2 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.729 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -15.373 | -9.3638E-03 | 5.7432E-04 | -4.1768E-04 | 2.9956E-04 | -1.4402E-04 | 4.1442E-05 | -7.0701E-06 |
| 4 | -5.2277 | -5.6276E-03 | 4.9366E-06 | 2.197E-04 | -1.4555E-04 | 5.1585E-05 | -1.1148E-05 | 1.4988E-06 |
| 5 | 2.0281 | 1.6984E-02 | -3.9833E-03 | 2.8943E-03 | -1.5484E-02 | 2.3169E-02 | -1.5112E-02 | 3.225E-03 |
| 6 | -4.1453 | 1.994E-02 | 2.5278E-02 | -8.4754E-02 | 1.0821E-01 | -6.9483E-02 | 2.0084E-02 | -2.1389E-03 |
| 7 | 4.7575 | -5.4567E-02 | 7.5315E-02 | -1.3488E-01 | 1.6947E-01 | -1.2226E-01 | 4.4483E-02 | -5.7015E-03 |
| 8 | -1.1638 | -4.8497E-02 | 7.0197E-02 | -6.2138E-02 | 6.0018E-02 | -3.8149E-02 | 1.7037E-02 | -5.1603E-03 |
| 9 | 46.541 | 1.5448E-03 | 3.2623E-02 | -2.3949E-02 | 1.0415E-02 | -5.4986E-03 | 2.8945E-03 | -9.7362E-04 |
| 10 | 90 | -2.4674E-02 | 4.7672E-02 | -1.2062E-02 | -8.0909E-03 | 6.8868E-03 | -2.3212E-03 | 4.188E-04 |
| 11 | -88.785 | -4.4066E-02 | 2.5763E-02 | -5.2347E-03 | -8.5405E-04 | 7.6265E-04 | -1.9792E-04 | 2.6599E-05 |
| 12 | -3.3219 | -3.031E-02 | 8.6252E-03 | -2.505E-03 | 1.4266E-03 | -4.2094E-04 | 6.1143E-05 | -4.6789E-06 |
| 13 | 90 | -1.3352E-01 | 5.1307E-02 | -1.3628E-02 | 2.879E-03 | -4.1594E-04 | 3.6585E-05 | -1.8351E-06 |
| 14 | -19.184 | -7.0559E-02 | 2.7538E-02 | -7.7084E-03 | 1.5448E-03 | -2.1474E-04 | 1.9963E-05 | -1.1712E-06 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 6.5981E-07 | -2.5554E-08 |
| 4 | -1.1712E-07 | 4.2707E-09 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -7.5565E-04 | 2.0379E-04 |
| 8 | 8.9319E-04 | -6.4224E-05 |
| 9 | 1.6775E-04 | -1.1288E-05 |
| 10 | -3.9477E-05 | 1.5216E-06 |
| 11 | -1.8558E-06 | 5.2884E-08 |
| 12 | 1.8167E-07 | -2.8216E-09 |
| 13 | 4.7183E-08 | -4.6176E-10 |
| 14 | 3.8701E-08 | -5.4337E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.462 | mm | 0.00985 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -6.711 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

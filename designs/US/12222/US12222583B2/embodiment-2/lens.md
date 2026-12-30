# Miniature camera lens, 7 elements, 2.462 mm, f/2.64

- lens: US12222583B2/embodiment-2
- source: US12222583B2
- example: Embodiment 2, in text.md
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
- Stop: 1.703 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.064 | 0.8 | 1.778 / 44.52 | element 1 |
| 2 | 2.761 | 2.691 | air |  |
| 3 | -8.688 | 1.62 | 2.03 / 33 | element 2, asphere |
| 4 | -4.497 | 1.558 | air | asphere |
| 5 | 2.92 | 0.552 | 1.5357 / 76.58 | element 3, asphere |
| 6 | -4.033 | 0.067 | air | asphere |
| 7 | 4.176 | 0.36 | 1.661 / 20.53 | element 4, asphere |
| 8 | 2.216 | 0.794 | air | asphere |
| 9 | -5.815 | 0.35 | 1.661 / 20.53 | element 5, asphere |
| 10 | -14.583 | 0.053 | air | asphere |
| 11 | 15.09 | 1.454 | 1.5444 / 55.82 | element 6, asphere |
| 12 | -4.024 | 0.5 | air | asphere |
| 13 | 34.135 | 0.46 | 1.661 / 20.53 | element 7, asphere |
| 14 | 3.282 | 0.2 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.525 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -14.368 | -8.7674E-03 | 4.9395E-05 | -1.107E-04 | 1.2595E-04 | -6.8522E-05 | 1.9972E-05 | -3.3169E-06 |
| 4 | -5.4743 | -5.6076E-03 | -1.1468E-04 | 2.8458E-04 | -1.4172E-04 | 4.1304E-05 | -7.5662E-06 | 8.7881E-07 |
| 5 | 2.3313 | 1.5058E-02 | -2.6072E-03 | 2.1296E-03 | -9.4009E-03 | 1.5241E-02 | -1.1454E-02 | 2.6601E-03 |
| 6 | -3.9626 | 1.4232E-02 | 4.1264E-02 | -1.0353E-01 | 1.1903E-01 | -7.264E-02 | 2.0498E-02 | -2.1539E-03 |
| 7 | -6.8695 | -5.0293E-02 | 8.4119E-02 | -1.6019E-01 | 1.8984E-01 | -1.3717E-01 | 5.3935E-02 | -9.1848E-03 |
| 8 | -2.2679 | -3.9735E-02 | 6.9424E-02 | -7.4965E-02 | 7.1093E-02 | -4.665E-02 | 2.1545E-02 | -6.4422E-03 |
| 9 | 12.831 | 3.5965E-02 | -6.3593E-03 | 2.5532E-02 | -3.987E-02 | 2.8337E-02 | -1.0927E-02 | 2.3395E-03 |
| 10 | 28.151 | 1.375E-02 | 2.2617E-02 | -1.3812E-03 | -1.7365E-02 | 1.3763E-02 | -5.0813E-03 | 1.0162E-03 |
| 11 | 8.0647 | -2.8673E-02 | 3.9246E-02 | -2.4305E-02 | 8.3689E-03 | -1.6782E-03 | 1.881E-04 | -9.647E-06 |
| 12 | -6.0178 | -2.5359E-02 | 1.7452E-02 | -3.4896E-03 | 3.2504E-04 | -1.7708E-05 | 1.3153E-06 | -1.2942E-07 |
| 13 | 59.972 | -1.3252E-01 | 6.7549E-02 | -2.0566E-02 | 4.1E-03 | -5.3224E-04 | 4.4225E-05 | -2.2589E-06 |
| 14 | -20.838 | -6.3002E-02 | 2.6626E-02 | -7.2925E-03 | 1.3201E-03 | -1.598E-04 | 1.2703E-05 | -6.2767E-07 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 2.9463E-07 | -1.0613E-08 |
| 4 | -6.0835E-08 | 2.0491E-09 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -1.2168E-04 | 1.592E-04 |
| 8 | 1.0712E-03 | -7.3743E-05 |
| 9 | -2.6195E-04 | 1.1992E-05 |
| 10 | -1.0583E-04 | 4.4891E-06 |
| 11 | 3.4236E-09 | 1.2832E-08 |
| 12 | 6.5168E-09 | -1.1535E-10 |
| 13 | 6.4354E-08 | -7.8033E-10 |
| 14 | 1.7272E-08 | -2.0069E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.462 | mm | 0.00985 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -6.814 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

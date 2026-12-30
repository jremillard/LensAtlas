# Zoom lens, 5 elements, 3.523 to 9.646 mm, f/4.16 to 7.1

- lens: US8472125B2/example-4
- source: US8472125B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.523 to 9.646
- f_number: 4.16 to 7.1
- half_field_deg: 47.17 to 23.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.523
to 9.646 mm at f/4.16 to 7.1, with a half field of 47.17 to 23.58 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2331 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.523 | 4.158 | 47.168 | 4.419 | 0.51 | 0.311 |
| 2 | 6.853 | 5.969 | 23.584 | 1.623 | 0.797 | 2.804 |
| 3 | 9.646 | 7.1 | 23.584 | 0.432 | 1.339 | 3.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.9658 | 0.7 | 1.74944 / 51.81 | element 1, asphere |
| 2 | 2.4449 | d2 | air | asphere |
| 3 | 2.3564 | 1.3412 | 1.61286 / 61.69 | element 2, asphere |
| 4 | -98.1335 | 0.6775 | air | asphere |
| 5 | 5 | 0.4662 | air |  |
| 6 | 11.2224 | 1.1538 | 1.54969 / 68.8 | element 3, asphere |
| 7 | -2.4396 | d7 | air | asphere |
| 8 | -1.5846 | 0.6 | 1.82114 / 24.05 | element 4, asphere |
| 9 | -14.6529 | 1.5229 | air | asphere |
| 10 | 12.3935 | 1.6097 | 1.82114 / 24.05 | element 5, asphere |
| 11 | -13.2328 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.71623E-03 | -1.09201E-04 | -3.5136E-06 | 3.7138E-07 |
| 2 | 0 | 3.04603E-03 | -4.92241E-05 | 1.49656E-04 | -3.94034E-05 |
| 3 | 0 | -1.08838E-03 | 7.29077E-04 | -2.98727E-04 | 1.21046E-04 |
| 4 | 0 | 8.64007E-03 | 1.45506E-04 | 3.64774E-04 | 8.58387E-05 |
| 6 | 0 | -2.89966E-02 | -2.02397E-02 | 2.49041E-03 | -1.37424E-02 |
| 7 | 0 | -2.93127E-02 | -1.08407E-02 | 3.0161E-03 | -3.61399E-03 |
| 8 | 0 | -9.29677E-04 | 2.02667E-02 | 4.70282E-03 | -1.42172E-03 |
| 9 | 0 | -1.31371E-03 | 1.11398E-02 | -2.35122E-03 | 1.57976E-04 |
| 10 | 0 | -4.7975E-03 | 4.50956E-04 | -2.20297E-05 | 5.22302E-07 |
| 11 | 0 | -1.42619E-03 | -4.92437E-05 | 1.16658E-05 | -6.1244E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.523 | mm | 0.0141 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.798 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 6.853 | mm | 0.0274 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 9.646 | mm | 0.0386 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.80778). The
  patent means something else, or the number was misread.

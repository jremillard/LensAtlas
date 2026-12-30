# Wide-angle lens, 5 elements, 0.93 mm, f/2

- lens: US10656378B2/example-2
- source: US10656378B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.93
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 0.93 mm at f/2, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5369 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0636 | 1 | 1.744 / 44.72 | element 1 |
| 2 | 2.8886 | 2.994 | air |  |
| 3 | 28 | 0.5 | 1.535 / 56.16 | element 2, asphere |
| 4 | 1.8 | 0.2879 | air | asphere |
| 5 | 7.6453 | 2.0459 | 1.661 / 20.37 | element 3, asphere |
| 6 | 33.4017 | 1.0738 | air | asphere |
| 7 | infinity | 0.3474 | air | stop |
| 8 | 2.0938 | 1.6995 | 1.553 / 71.68 | element 4 |
| 9 | -1.7925 | 0.05 | air |  |
| 10 | -232.6656 | 0.7814 | 1.661 / 20.37 | element 5, asphere |
| 11 | 31.0419 | 0.3308 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 1.2473 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.904487E-03 | -1.681899E-02 | 7.896167E-03 | -1.638335E-03 | 1.647444E-04 | -6.491633E-06 |
| 4 | -10.8 | 2.398638E-01 | -9.918802E-02 | 1.209868E-02 | 0 | 0 | 0 |
| 5 | 0 | 1.152417E-01 | 3.81448E-03 | -1.533138E-02 | 2.884126E-03 | -2E-16 | 0 |
| 6 | 0 | 1.023612E-01 | -2.278481E-02 | 2.887793E-02 | 0 | 0 | 0 |
| 10 | 0 | -4.978045E-02 | -1.158165E-01 | 1.138644E-01 | -8.197834E-02 | 0 | 0 |
| 11 | 0 | -2.296058E-03 | -3.377176E-02 | 1.310583E-02 | -7.25748E-03 | 1.537473E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.93 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.25021). The
  patent means something else, or the number was misread.
- The field is the one the patent names for the invention as a whole, not next to the table.

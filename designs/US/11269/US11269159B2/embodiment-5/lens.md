# Wide-angle lens, 4 elements, 1.73 mm

- lens: US11269159B2/embodiment-5
- source: US11269159B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.73
- f_number: not given
- half_field_deg: 77.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.73 mm, with a half field
of 77.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 77.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.6534 | 0.7361 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.6307 | 1.4591 | air | asphere |
| 3 | 48.6117 | 0.5921 | 1.62 / 23.5 | element 2, asphere |
| 4 | 17.1507 | 0.2643 | air | asphere |
| 5 | infinity | 0.414 | air | stop in the patent, stop |
| 6 | 7.5808 | 1.8099 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -1.8099 | 0.4314 | air | 6 in the patent, asphere |
| 8 | 3.285 | 2 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 5.3398 | 0.8883 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.6497 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.54E-03 | -5.3624E-04 | -1.491E-05 | 1.7887E-05 | -2.5896E-06 | 1.5808E-07 | -3.6392E-09 |
| 2 | -1.1275 | 4.4641E-02 | -3.2483E-02 | 5.6725E-02 | -4.9217E-02 | 2.3141E-02 | -5.3211E-03 | 4.5733E-04 |
| 3 | 0 | -3.287E-02 | -9.5164E-03 | 4.7532E-02 | -6.8414E-02 | 4.8439E-02 | -1.6496E-02 | 2.1575E-03 |
| 4 | 0 | -3.148E-02 | 1.4375E-01 | -3.7668E-01 | 6.5893E-01 | -6.6403E-01 | 3.5847E-01 | -7.8597E-02 |
| 6 | -2.5714 | -1.2423E-02 | 4.0228E-03 | -8.0603E-04 | -4.3021E-03 | 4.1936E-03 | -1.4591E-03 | 1.7929E-04 |
| 7 | -0.5071 | 8.3009E-03 | -5.1026E-03 | 8.2095E-04 | 1.176E-04 | -1.2137E-04 | 1.6078E-05 | 8.7169E-07 |
| 8 | 0.3209 | 5.2285E-03 | -2.0828E-03 | -1.4501E-03 | 1.0758E-03 | -3.3693E-04 | 4.9948E-05 | -2.8871E-06 |
| 9 | 0 | 1.5788E-02 | 2.8522E-03 | -2.9971E-03 | 1.5274E-03 | -4.8658E-04 | 7.6796E-05 | -4.6875E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.73 | mm | 0.00692 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.73842). The
  patent means something else, or the number was misread.

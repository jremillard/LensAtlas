# Miniature camera lens, 5 elements, 3.835 mm, f/2.81

- lens: US8654242B2/example-6
- source: US8654242B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.835
- f_number: 2.81
- half_field_deg: 37.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.835 mm at f/2.81, with a half field of 37.76 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.761 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.236 | 0.647 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -42.678 | 0.033 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 2.357 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.36 | 0.524 | air | asphere |
| 6 | 7.395 | 1.121 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.941 | 0.357 | air | asphere |
| 8 | -1.344 | 0.527 | 1.583 / 29.9 | element 4, asphere |
| 9 | -0.872 | 0.278 | air | asphere |
| 10 | -1.806 | 0.4 | 1.583 / 29.9 | element 5, asphere |
| 11 | 2.033 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.48416 | 6.2022E-03 | 1.2688E-02 | -2.0923E-02 | 3.8887E-02 | -2.2333E-02 | 8.0946E-03 |
| 2 | 30 | 1.8148E-02 | 4.5831E-02 | 2.1614E-02 | 4.785E-02 | -3.1321E-01 | 3.4145E-01 |
| 4 | -7.9264 | -7.7259E-02 | 1.4459E-01 | -2.1988E-01 | 7.8239E-02 | 5.3451E-01 | -6.6564E-01 |
| 5 | -4.2977 | 1.724E-02 | 5.2157E-03 | -4.3614E-02 | 1.2269E-01 | -1.3591E-01 | 5.2619E-02 |
| 6 | -21.871 | -1.4041E-03 | 3.9112E-03 | 3.2744E-03 | -6.5404E-03 | 4.0016E-03 | -6.3046E-04 |
| 7 | -0.64925 | 2.1294E-02 | -3.0928E-02 | 1.2773E-02 | 2.0293E-03 | -3.9101E-03 | 1.2154E-03 |
| 8 | -0.3817 | 7.0768E-04 | 5.1133E-02 | 2.196E-03 | -3.6E-03 | -1.3145E-04 | 2.9503E-04 |
| 9 | -2.8083 | -1.2292E-01 | 7.5377E-02 | -5.1493E-03 | -1.7963E-04 | -6.6572E-04 | 1.0588E-04 |
| 10 | -9.1558 | -8.8401E-02 | 1.9664E-02 | 7.6076E-04 | -5.4302E-04 | 1.9121E-04 | -3.1131E-05 |
| 11 | -16.462 | -5.0043E-02 | 1.1612E-02 | -2.7922E-03 | 4.8456E-04 | -5.072E-05 | 2.3128E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.835 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.846 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

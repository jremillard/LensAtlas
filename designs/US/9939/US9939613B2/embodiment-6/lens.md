# Wide-angle lens, 5 elements, 1.042 mm, f/2.07

- lens: US9939613B2/embodiment-6
- source: US9939613B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.042
- f_number: 2.07
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single
focal length lens system, camera, and automobile". It has 5 elements and 3 aspheric surfaces. The
focal length is 1.042 mm at f/2.07, with a half field of 53.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0062 | 0.6 | 1.83481 / 42.7 | element 1 |
| 2 | 3.007 | 2.4028 | air |  |
| 3 | -27.0692 | 0.7376 | 1.7725 / 49.6 | element 2 |
| 4 | 1.8906 | 0.7743 | air |  |
| 5 | 141.8281 | 2.8205 | 1.90366 / 31.3 | element 3 |
| 6 | -4.1616 | 0.2077 | air |  |
| 7 | infinity | 0.7863 | air | stop |
| 8 | 2.7006 | 3.0519 | 1.72903 / 54 | element 4, asphere |
| 9 | -1.3696 | 0.5 | 2.1478 / 17.3 | element 5, asphere |
| 10 | -2.9999 | 1.3678 | air | asphere |
| 11 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.0959574 | 3.40436E-03 | 2.98797E-03 | -6.90765E-04 |
| 9 | -1.00383 | -2.77855E-02 | 4.22185E-04 | 6.41574E-03 |
| 10 | -11.4849 | -2.72463E-02 | 1.80108E-02 | 1.82867E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0424 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 53.5 deg | 1.9453 | mm | 0.0389 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.989215). The patent means something else, or the number was misread.

# Infrared lens, 4 elements, 3.24 mm, f/2.27

- lens: US10466442B2/embodiment-4
- source: US10466442B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.24
- f_number: 2.27
- half_field_deg: 10.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.24 mm at f/2.27, with a half field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 720 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.018 | air | stop |
| 2 | infinity | 0.312 | 1.451 / 67.8 |  |
| 3 | infinity | 0.018 | air |  |
| 4 | infinity | 0.396 | 1.508 / 64.2 |  |
| 5 | infinity | 0.096 | air |  |
| 6 | 1.158 | 0.74 | 1.616 / 23.3 | element 1, asphere |
| 7 | -1.008 | 0.096 | air | asphere |
| 8 | -0.846 | 0.3 | 1.634 / 20.4 | element 2, asphere |
| 9 | 1.25 | 0.319 | air | asphere |
| 10 | 0.611 | 0.3 | 1.616 / 23.3 | element 3, asphere |
| 11 | 0.543 | 0.709 | air | asphere |
| 12 | -2.847 | 0.536 | 1.616 / 23.3 | element 4, asphere |
| 13 | -0.966 | 0.24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.98211 | 4.6021E-02 | -9.2945E-03 | 1.8658E-02 | 0 | 0 |
| 7 | -13.406 | 2.7576E-01 | -1.1648E-01 | 4.8126E-02 | 0 | 0 |
| 8 | -13.123 | 5.8041E-01 | -3.0638E-01 | 9.8237E-02 | 1.1202E-01 | 0 |
| 9 | 0.30934 | -5.3284E-01 | 2.773E+00 | -5.788E+00 | 4.3819E+00 | 0 |
| 10 | -3.5495 | -8.6162E-02 | -3.338E+00 | 1.1925E+01 | -2.5154E+01 | 0 |
| 11 | -0.22348 | -1.1634E+00 | -1.8105E+00 | 1.3649E+01 | -3.9172E+01 | 2.9825E-08 |
| 12 | -80.775 | -5.3588E-01 | 1.9814E+00 | -8.0464E+00 | 2.3971E+01 | -2.9047E+01 |
| 13 | -7.0637 | -1.0104E+00 | 2.4379E+00 | -7.214E+00 | 1.3214E+01 | -1.0494E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.75 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.66 | mm | 0.0933 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

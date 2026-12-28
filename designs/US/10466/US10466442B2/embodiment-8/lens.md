# Infrared lens, 4 elements, 3.16 mm, f/2.17

- lens: US10466442B2/embodiment-8
- source: US10466442B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.16
- f_number: 2.17
- half_field_deg: 13.2
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.16 mm at f/2.17, with a half field of 13.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.237 | 1.451 / 67.8 |  |
| 3 | infinity | 0.015 | air |  |
| 4 | infinity | 0.299 | 1.508 / 64.2 |  |
| 5 | infinity | 0.08 | air |  |
| 6 | 1.1 | 0.678 | 1.594 / 26 | element 1, asphere |
| 7 | -1.485 | 0.099 | air | asphere |
| 8 | -0.567 | 0.289 | 1.634 / 20.4 | element 2, asphere |
| 9 | -9.008 | 0.098 | air | asphere |
| 10 | 0.488 | 0.25 | 1.626 / 21.5 | element 3, asphere |
| 11 | 0.477 | 1.237 | air | asphere |
| 12 | -11.866 | 0.5 | 1.617 / 23.5 | element 4, asphere |
| 13 | -1.434 | 0.122 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1.2584 | 8.9348E-02 | -2.0224E-01 | 4.0191E-01 | -8.9318E-01 | 5.5802E-01 |
| 7 | -7.8209 | 3.7559E-01 | -2.1187E+00 | 6.9509E+00 | -8.645E+00 | 3.6031E+00 |
| 8 | -6.5102 | 6.6367E-01 | -2.0129E+00 | 7.2273E+00 | -9.0508E+00 | 4.1968E+00 |
| 9 | 65.785 | 1.3676E+00 | -6.4244E+00 | 2.8473E+01 | -6.5896E+01 | 6.6661E+01 |
| 10 | -1.9532 | 5.2032E-03 | -1.9039E+00 | -3.9046E-01 | 4.1296E+00 | -4.3081E+00 |
| 11 | -0.9842 | 3.465E-01 | -6.889E+00 | 1.7603E+01 | -1.9328E+01 | 4.2202E+00 |
| 12 | -99 | -9.2676E-02 | 8.0382E-01 | -2.562E+00 | 4.4182E+00 | -2.8376E+00 |
| 13 | 1.1995 | -1.7465E-01 | 1.4557E+00 | -4.0995E+00 | 6.0368E+00 | -3.2081E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.18 | mm | 0.00944 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.97 | mm | 0.00776 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element3` (calculated 4.36192): thick meniscus with nearly equal radii
  (0.488 and 0.477); its focal length is very sensitive to the rounding of the data (calculated
  4.362, printed 4.32).

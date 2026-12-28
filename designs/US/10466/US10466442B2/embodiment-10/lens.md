# Infrared lens, 4 elements, 3.4 mm, f/2.27

- lens: US10466442B2/embodiment-10
- source: US10466442B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.4
- f_number: 2.27
- half_field_deg: 10.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length
is 3.4 mm at f/2.27, with a half field of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 756 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.019 | air | stop |
| 2 | infinity | 0.328 | 1.451 / 67.8 |  |
| 3 | infinity | 0.019 | air |  |
| 4 | infinity | 0.416 | 1.508 / 64.2 |  |
| 5 | infinity | 0.101 | air |  |
| 6 | 1.891 | 0.756 | 1.966 / 25.5 | element 1 |
| 7 | 4.85 | 0.063 | air |  |
| 8 | 0.842 | 0.41 | 1.634 / 20.4 | element 2, asphere |
| 9 | 0.572 | 0.747 | air | asphere |
| 10 | -1.896 | 0.265 | 1.634 / 20.4 | element 3, asphere |
| 11 | -2.272 | 0.278 | air | asphere |
| 12 | -1.704 | 0.631 | 1.535 / 56 | element 4, asphere |
| 13 | -0.886 | 0.252 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.76922 | 8.9115E-02 | 1.0811E-01 | -1.9393E-01 | 1.4034E-01 | 0 |
| 9 | -0.97888 | 4.1375E-01 | 3.9869E-01 | -4.1744E-01 | -2.8902E+00 | 0 |
| 10 | 0.36951 | 1.2575E-01 | -9.1451E-01 | 5.8024E+00 | -3.4377E+01 | 0 |
| 11 | 4.4648 | 8.2668E-01 | -3.9448E-01 | 1.1866E+01 | -3.8721E+01 | 2.8948E+01 |
| 12 | 1.2831 | 4.7084E-01 | -4.2016E-01 | 5.5071E+00 | -1.1334E+01 | 7.0299E+00 |
| 13 | 0.0062063 | 4.956E-02 | 8.7141E-02 | -4.108E-02 | 3.7008E-01 | 8.4198E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.81 | mm | 0.0545 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.8 | mm | 0.198 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

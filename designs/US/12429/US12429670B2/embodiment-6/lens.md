# Infrared lens, 5 elements, 0.95 mm, f/1.37

- lens: US12429670B2/embodiment-6
- source: US12429670B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 1.37
- half_field_deg: 66.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 0.95 mm
at f/1.37, with a half field of 66.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.3245 | 0.35 | 1.536 / 56.1 | element 1, asphere |
| 2 | -9.99 | 0.871 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | -4.5807 | 0.65 | 1.616 / 23.5 | element 2, asphere |
| 5 | -6.8251 | 0.05 | air | asphere |
| 6 | infinity | 0.05 | air |  |
| 7 | 1.5396 | 0.501 | 1.616 / 23.5 | element 3, asphere |
| 8 | -2.0899 | 0.182 | air | asphere |
| 9 | -0.6682 | 0.76 | 1.535 / 56 | element 4, asphere |
| 10 | -1.0114 | 0.05 | air | asphere |
| 11 | 1.6158 | 0.973 | 1.634 / 20.4 | element 5, asphere |
| 12 | 12.1206 | 0.482 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.776 | 3.1073261E-01 | -3.4772009E-01 | 3.0870254E-01 | -2.0118081E-01 | 9.1952392E-02 | -2.8295207E-02 | 5.5478048E-03 |
| 2 | -90 | 1.0573376E+00 | -2.3092635E+00 | 5.2768882E+00 | -9.5670755E+00 | 1.2450919E+01 | -1.1089191E+01 | 6.4407681E+00 |
| 4 | -2.27419 | -2.2042096E-01 | 1.7208578E+00 | -4.289579E+01 | 5.3456115E+02 | -3.7788991E+03 | 1.5341892E+04 | -3.3421715E+04 |
| 5 | 10.4519 | -8.4699825E-01 | 1.6327696E+00 | -6.9742544E+00 | 3.1091552E+01 | -8.1893865E+01 | 1.2439748E+02 | -1.0252047E+02 |
| 7 | 0.0304405 | -6.2161491E-01 | 1.3662133E+00 | -7.4226069E+00 | 2.1812317E+01 | -3.4855421E+01 | 3.3058273E+01 | -1.8752745E+01 |
| 8 | -72.9869 | -2.4784333E-01 | 4.5014403E+00 | -1.8313185E+01 | 4.218304E+01 | -6.4986551E+01 | 6.8825678E+01 | -4.9348622E+01 |
| 9 | -0.986723 | 1.3877835E+00 | -1.2764365E+00 | 3.7552723E+00 | -1.3527703E+01 | 2.6660501E+01 | -3.1361715E+01 | 2.3114528E+01 |
| 10 | -0.932519 | 5.2642066E-01 | -1.5000423E+00 | 3.9149283E+00 | -7.6169547E+00 | 1.035725E+01 | -9.385729E+00 | 5.4892283E+00 |
| 11 | -0.188509 | 1.9746938E-01 | -1.2439116E+00 | 3.4421224E+00 | -6.224657E+00 | 7.6068181E+00 | -6.3662948E+00 | 3.6349808E+00 |
| 12 | 25.9315 | -1.1682513E-01 | 4.1683277E-01 | -7.9982897E-01 | 1.2029285E+00 | -1.3679212E+00 | 1.1036427E+00 | -6.1906428E-01 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 1 | -6.2325648E-04 | 3.036644E-05 | 0 | 0 |
| 2 | -2.2089499E+00 | 3.3773746E-01 | 0 | 0 |
| 4 | 3.0310835E+04 | 0 | 0 | 0 |
| 5 | 3.5563585E+01 | 0 | 0 | 0 |
| 7 | 5.8991075E+00 | -7.9329025E-01 | 0 | 0 |
| 8 | 2.2900865E+01 | -6.2107671E+00 | 7.4670069E-01 | 0 |
| 9 | -1.0515441E+01 | 2.7074352E+00 | -3.0261116E-01 | 0 |
| 10 | -1.9835283E+00 | 4.0285286E-01 | -3.5253915E-02 | 0 |
| 11 | -1.3864988E+00 | 3.3619989E-01 | -4.6479694E-02 | 2.7496044E-03 |
| 12 | 2.3577382E-01 | -5.7869753E-02 | 8.2072776E-03 | -5.0840105E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.42 | mm | 0.203 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.14 | mm | 0.129 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

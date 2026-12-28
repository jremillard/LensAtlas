# Infrared lens, 5 elements, 0.8 mm, f/1.37

- lens: US12429670B2/embodiment-5
- source: US12429670B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 1.37
- half_field_deg: 66
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 0.8 mm
at f/1.37, with a half field of 66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.1168 | 0.55 | 1.616 / 23.5 | element 1, asphere |
| 2 | 1.23 | 0.35 | air | asphere |
| 3 | 1.6019 | 0.55 | 1.553 / 37.4 | element 2, asphere |
| 4 | 1.7802 | 0.45 | air | asphere |
| 5 | infinity | 0.039 | air | stop |
| 6 | 11.0447 | 0.845 | 1.57 / 28.3 | element 3, asphere |
| 7 | -1.0964 | 0.283 | air | asphere |
| 8 | 4.0184 | 0.579 | 1.571 / 60.6 | element 4, asphere |
| 9 | 2.8536 | 0.19 | air | asphere |
| 10 | infinity | 0.152 | air |  |
| 11 | 0.9821 | 0.514 | 1.634 / 20.3 | element 5, asphere |
| 12 | 9.8039 | 0.345 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.381582 | 1.0819607E-01 | -4.8615831E-02 | 1.3139241E-02 | -2.3356971E-03 | 2.9766482E-04 | -2.5579122E-05 | 1.223992E-06 |
| 2 | -0.535333 | -2.7959294E-01 | 7.825931E-01 | -1.4440482E+00 | 1.8596919E+00 | -1.8666311E+00 | 1.2362531E+00 | -4.5003984E-01 |
| 3 | -0.941821 | -4.4975078E-01 | 2.0307793E+00 | -5.297387E+00 | 9.873954E+00 | -1.1313503E+01 | 6.7488126E+00 | -1.5895904E+00 |
| 4 | 2.5577 | 3.1189633E-01 | -1.4022562E+00 | 1.2317367E+01 | 4.6462389E+01 | -7.7564252E+02 | 3.5316767E+03 | -7.2605636E+03 |
| 6 | -79.284 | 6.0163347E-02 | -1.7902742E+00 | 1.7205007E+01 | -9.4811418E+01 | 3.0497203E+02 | -5.1566547E+02 | 3.6252474E+02 |
| 7 | 0.229689 | 5.4318864E-02 | 3.5044575E-01 | -8.9401357E-01 | 2.6242647E-02 | 4.7713721E+00 | -8.4837517E+00 | 5.1949341E+00 |
| 8 | 0.14929 | -1.5803199E-01 | 1.1820663E+00 | -3.7551276E+00 | 8.20103E+00 | -1.1708575E+01 | 1.0552312E+01 | -5.4035635E+00 |
| 9 | -91.7085 | -4.4318744E-01 | 8.1129181E-01 | 3.1020376E-03 | -6.7052467E+00 | 2.6825221E+01 | -5.4934552E+01 | 6.4569778E+01 |
| 11 | -0.454156 | -5.6676857E-01 | 6.9105995E-01 | -3.4435813E+00 | 1.3476696E+01 | -3.529392E+01 | 5.6897877E+01 | -5.4563822E+01 |
| 12 | 28.4076 | 1.4963293E-01 | -1.1186148E+00 | 3.803436E+00 | -8.8289886E+00 | 1.3062776E+01 | -1.2063674E+01 | 6.7395032E+00 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.0302049E-08 | 0 |
| 2 | 6.7763059E-02 | 0 |
| 3 | 0 | 0 |
| 4 | 5.7730511E+03 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 1.2006126E+00 | 0 |
| 9 | -4.1325657E+01 | 1.1245109E+01 |
| 11 | 2.8693354E+01 | -6.423684E+00 |
| 12 | -2.0916978E+00 | 2.7744539E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.56 | mm | 0.0125 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.79 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.05 | mm | 0.168 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

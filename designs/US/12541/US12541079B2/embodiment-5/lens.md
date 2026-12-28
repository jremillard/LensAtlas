# Infrared lens, 3 elements, 1.13 mm, f/1.4

- lens: US12541079B2/embodiment-5
- source: US12541079B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.13
- f_number: 1.4
- half_field_deg: 30
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.13 mm at f/1.4, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.005 | air | stop |
| 2 | 1.2542 | 0.429 | 1.634 / 20.4 | element 1, asphere |
| 3 | -1.4775 | 0.261 | air | asphere |
| 4 | -0.3032 | 0.22 | 1.634 / 20.4 | element 2, asphere |
| 5 | -0.3837 | 0.035 | air | asphere |
| 6 | 1.343 | 0.485 | 1.634 / 20.4 | element 3, asphere |
| 7 | 1.7397 | 0.047 | air | asphere |
| 8 | infinity | 0.15 | 1.508 / 64.2 |  |
| 9 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3147 | -4.5984355E-01 | -2.0764716E+00 | 3.0191641E+00 | -1.4969229E+01 | -3.7702398E+02 | 8.7561475E+02 | 0 |
| 3 | 0.270491 | -8.261682E-01 | -1.4125353E+00 | -2.5613596E+00 | 1.849635E+01 | -3.7273536E+01 | 3.8382176E+00 | 0 |
| 4 | -1 | 8.2337943E-01 | 3.5884952E+01 | -4.2864011E+02 | 2.7803678E+03 | -1.0172553E+04 | 1.9932183E+04 | -1.6226012E+04 |
| 5 | -1 | 1.4123476E+00 | 1.0055916E+01 | -1.0944189E+02 | 5.6828497E+02 | -1.6242918E+03 | 2.3557555E+03 | -1.2932304E+03 |
| 6 | -0.187777 | -1.7004994E-01 | 1.0890507E-01 | -2.7796231E+01 | 1.0607285E+02 | -5.5807917E+01 | -6.7605637E+02 | 9.5247563E+02 |
| 7 | -3.26301 | -1.8284658E+00 | 1.164257E+01 | -5.8554631E+01 | 1.5960312E+02 | -2.5176559E+02 | 2.0841742E+02 | -6.3524748E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.13 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 37.68 | mm | 0.301 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

# Camera lens, 9 elements, 36.074 mm, f/2.09

- lens: US9671594B2/example-4
- source: US9671594B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.074
- f_number: 2.09
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 36.074 mm at f/2.09, with a half field of 23.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 2.62 | 1.883 / 40.76 | element 1 |
| 2 | 226.26139 | 0.125 | air |  |
| 3 | 27.00151 | 4.031 | 1.755 / 52.32 | element 2 |
| 4 | -963.15334 | 1 | 1.89286 / 20.36 | element 3 |
| 5 | 83.83148 | 2.987 | air |  |
| 6 | infinity | 0.825 | 1.72916 / 54.68 | element 4 |
| 7 | 20.90289 | 7.745 | air |  |
| 8 | infinity | 4.369 | air | stop |
| 9 | 132.64135 | 3.125 | 1.61881 / 63.85 | element 5, asphere |
| 10 | -22.55749 | 0.2 | air | asphere |
| 11 | -20.33667 | 4.51 | 1.7725 / 49.6 | element 6 |
| 12 | -10.34 | 1.06 | 1.60342 / 38.03 | element 7 |
| 13 | 20.8906 | 7.75 | 1.7725 / 49.6 | element 8 |
| 14 | -20.8906 | 5.52 | air |  |
| 15 | -15.36722 | 1.325 | 1.51633 / 64.06 | element 9, asphere |
| 16 | -249.99776 | 8.063 | air | asphere |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1.04748686 | -2.2760733E-19 | -2.0802349E-05 | -4.3298867E-06 | -5.7918884E-05 | 5.5640025E-05 | -2.0682261E-05 | 1.4025478E-06 |
| 10 | -0.54007933 | 3.6454439E-17 | 1.8590544E-06 | 8.4841462E-05 | -1.5151813E-04 | 1.0379053E-04 | -3.3410644E-05 | 3.0330865E-06 |
| 15 | -2.6703883 | 0 | 5.7707695E-04 | -6.4935563E-04 | 1.4360508E-04 | 1.860024E-05 | -1.0995732E-05 | 5.1433688E-07 |
| 16 | 9.635854 | -7.1424225E-18 | 6.8477709E-04 | -7.1084551E-04 | 2.0464387E-04 | -9.896307E-06 | -6.2909189E-06 | 1.0715947E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 1.2682209E-06 | -3.3648635E-07 | -4.8562607E-09 | 1.2382396E-08 | -1.1519757E-09 | -1.5418714E-10 | 2.8707759E-11 |
| 10 | 1.1227591E-06 | -3.0739112E-07 | 7.7876053E-10 | 7.8282607E-09 | -5.8116932E-10 | -9.0666938E-11 | 1.0923249E-11 |
| 15 | 3.2208451E-07 | -3.8512188E-08 | -4.3737797E-09 | 8.8275348E-10 | 1.8834119E-11 | -1.0067855E-11 | 1.8028145E-13 |
| 16 | 4.1489575E-08 | -2.2483287E-08 | 7.638923E-10 | 2.1971177E-10 | -1.5875357E-11 | -1.0219485E-12 | 1.1535417E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | -4.6391994E-14 | -2.1169257E-13 | 9.1275014E-15 | 1.0990701E-16 |
| 10 | 4.7095043E-13 | -8.3446083E-14 | -7.3334746E-16 | 2.3426684E-16 |
| 15 | 5.7913664E-14 | -2.2936538E-15 | -1.3392053E-16 | 7.1330757E-18 |
| 16 | 1.4043568E-15 | -3.5244204E-16 | 2.6137472E-18 | 2.9521639E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.074 | mm | 0.144 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

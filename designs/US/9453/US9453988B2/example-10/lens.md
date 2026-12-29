# Camera lens, 6 elements, 4.72 mm

- lens: US9453988B2/example-10
- source: US9453988B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: 1.6
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.72 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7618 | 0.80027 | 1.58913 / 61.1 | element 1 |
| 2 | 2.7409 | 2.54268 | air |  |
| 3 | 8.5466 | 3.0002 | 1.83481 / 42.7 | element 2 |
| 4 | -5.7946 | -0.1 | air |  |
| 5 | infinity | 1.19089 | air | stop |
| 6 | -4.3427 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 6.2952 | 0.40004 | air | asphere |
| 8 | 5.8772 | 1.72103 | 1.491 / 57.6 | element 4, asphere |
| 9 | -13.2944 | 0.22 | air | asphere |
| 10 | 3.7588 | 2.4 | 1.491 / 57.6 | element 5, asphere |
| 11 | -10.1934 | 0.7 | air | asphere |
| 12 | -14.7046 | 0.7 | 1.84666 / 23.8 | element 6 |
| 13 | -98.6031 | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.7387647E-03 | -2.6936635E-02 | 1.0314801E-02 | 8.0652395E-03 | -5.3427611E-03 | 8.4192896E-04 | 0 |
| 7 | -1 | -6.4215337E-03 | -2.2108331E-02 | 4.4215554E-04 | 1.2337135E-02 | -5.8089304E-03 | 6.9882512E-04 | 7.7273291E-05 |
| 8 | 0 | 0 | 1.3310999E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 8.7386537E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 2.6557595E-03 | -1.2984995E-02 | 5.906228E-03 | -2.319735E-03 | 6.114196E-04 | -9.008474E-05 | 0 |
| 11 | 0 | 1.4403434E-02 | -1.6569304E-02 | 1.1971202E-02 | -3.9646144E-03 | 4.8708591E-04 | -3.154344E-06 | 0 |

| surface | A10 |
|---|---|
| 6 | 0 |
| 7 | -1.4400348E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

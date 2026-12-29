# Camera lens, 7 elements, 4.87 mm

- lens: US9507127B2/example-23
- source: US9507127B2
- example: Example 23, TABLE-US-00023 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.87
- f_number: 1.5
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.87 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.9741 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 4.5328 | 2.2 | air |  |
| 3 | 68.7766 | 2.8999 | 1.9037 / 31.3 | element 2 |
| 4 | -14.8812 | 0.2497 | air |  |
| 5 | 22.8806 | 2 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -9.6486 | 0.2 | air | asphere |
| 7 | infinity | 0.7498 | air | stop |
| 8 | -7.1168 | 1.0001 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 16.1226 | 0.6 | air | asphere |
| 10 | 80.6488 | 3 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -5.8923 | 0.1072 | air | asphere |
| 12 | 5.8806 | 3.75 | 1.618 / 63.3 | element 6 |
| 13 | -8.8513 | 0.9025 | air |  |
| 14 | -4.9121 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.3499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 1.3421626E-04 | -8.0860083E-04 | 1.3499613E-03 | -2.7415173E-04 | 1.2332607E-06 | 7.3377169E-06 | 0 |
| 6 | 0 | 3.3134245E-03 | 4.6827087E-03 | 6.5996414E-04 | -2.7402194E-04 | 5.7525391E-05 | -2.1410289E-05 | 0 |
| 8 | 0 | 1.0800831E-02 | 1.0393327E-02 | -2.6599076E-03 | 1.2000222E-04 | -8.9992234E-05 | -1.5226181E-05 | 1.9045593E-06 |
| 9 | 0 | 2.0123379E-02 | -5.1529673E-03 | 3.4352523E-03 | -4.2668625E-04 | -2.4318213E-05 | -1.0019977E-05 | 0 |
| 10 | 0 | 5.1623525E-03 | 1.6503112E-03 | -4.077861E-03 | 1.484318E-03 | 1.0208083E-03 | -4.5662131E-04 | -7.6888809E-05 |
| 11 | 0 | -5.1947139E-03 | 4.2061642E-03 | -2.0339947E-03 | 6.7475444E-04 | -4.6555276E-04 | 1.4330343E-04 | 4.7558816E-05 |
| 14 | -3.1798927 | -2.2058279E-03 | -2.6804717E-03 | -1.3195433E-03 | 3.5054433E-04 | 0 | 0 | 0 |

| surface | A10 | A11 |
|---|---|---|
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 6.3289655E-05 | -8.4938625E-06 |
| 11 | -3.433226E-05 | 4.995413E-06 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.87 | mm | 0.0195 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

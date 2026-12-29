# Camera lens, 5 elements, 11.34 mm

- lens: US7106522B2/embodiment-1
- source: US7106522B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.34
- f_number: 4.14
- half_field_deg: 17.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 5 elements and 5
aspheric surfaces. The focal length is 11.34 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.865 | 1.32 | 1.8061 / 40.74 | element 1, asphere |
| 2 | 5.385 | 1.59 | air | asphere |
| 3 | 8.83 | 1.86 | 1.8467 / 23.78 | element 2 |
| 4 | 25.847 | 6.043 | air |  |
| 5 | infinity | 0.22 | air | stop |
| 6 | 4.326 | 2.09 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -16.927 | 0.22 | air | asphere |
| 8 | 16.431 | 0.94 | 1.8211 / 24.06 | element 4 |
| 9 | 3.779 | 11.563 | air | asphere |
| 10 | 51.571 | 1.59 | 1.7725 / 49.62 | element 5 |
| 11 | -19.128 | 1.872 | air |  |
| 12 | infinity | 2 | 1.5168 / 64.2 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.49652E-04 | 1.1782E-05 | -2.6574E-07 | 2.27204E-09 |
| 2 | -0.029739 | -6.33576E-04 | -2.0221E-06 | 3.49313E-07 | -3.82755E-08 |
| 6 | -1.173577 | 1.02349E-03 | -7.375E-05 | 8.32566E-06 | -2.11766E-06 |
| 7 | 0.177981 | 2.11388E-04 | -1.19775E-05 | -2.92611E-05 | 1.24517E-06 |
| 9 | 0.129121 | 2.00441E-03 | -2.33347E-04 | 1.82909E-04 | -2.02375E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.34 | mm | 0.0454 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07106522-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: half of the full angle in the text for this zoom position.
- Aperture: the text prints this F-number for this zoom position.

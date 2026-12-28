# Zoom lens, 4 elements, 10.55 mm, f/6.2

- lens: US7142372B2/embodiment-1
- source: US7142372B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.55
- f_number: 6.2
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 10.55 mm at f/6.2, with a half field of 11.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.722 | 1 | 1.49176 / 57.4 | element 1, asphere |
| 2 | 5.028 | 0.78 | air |  |
| 3 | 1.693 | 1.7 | 1.43875 / 95 | element 2, stop, asphere |
| 4 | 7.39 | 8.94 | air | asphere |
| 5 | 26.775 | 0.6 | 1.76182 / 26.5 | element 3 |
| 6 | 3.917 | 1.65 | 1.497 / 81.6 | element 4 |
| 7 | -3.44 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.4856 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.5518E-03 | 3.6735E-04 | -8.1456E-05 | 4.6306E-06 |
| 3 | 0 | -7.7626E-03 | 2.2192E-03 | -1.5143E-03 | 0 |
| 4 | 0 | 4.4144E-02 | -1.121E-04 | 1.7043E-02 | 0 |
| 7 | 0 | 1.2601E-02 | -2.3819E-03 | 5.8418E-04 | -5.1456E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.55 | mm | 0.0422 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.4856 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07142372-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints the spaces of the other zoom positions: d7 = 2.8, 4.6, 6.2.

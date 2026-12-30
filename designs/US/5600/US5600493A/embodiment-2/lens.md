# Lens of two elements for reading a page, 0.112x, f/8, embodiment 2

- lens: US5600493A/embodiment-2
- source: US5600493A
- example: Second embodiment, Table 2, in text.md
- type: copying lens
- elements: 2
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 0.9979
- f_number: 8
- magnification: -0.112
- wavelength_um: 0.5461
- reading: AI

## Description

A lens by Fuji for fax machines and scanners. It shrinks a line of the page nine times onto a
sensor. One glass lens and one aspheric plastic lens stand almost symmetrically around the stop. All
lengths are for a focal length of 1; the plots are for 25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. The lengths are for a focal length of 1. Multiply
  by 25 for the lens of the plots.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.9533 from surface 1.
- Stop: 0.08736 behind surface 2, the middle of the space.
- F-number 8 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.24918 | 0.12596 | 1.80645 |  |
| 2 | 0.2969 | 0.17473 | air | stop somewhere in this space |
| 3 | -0.25943 | 0.10514 | 1.49953 | asphere |
| 4 | -0.29334 | 0.6 | air | asphere |
| 5 | infinity | 0.028 | 1.51825 | cover glass of the sensor |
| 6 | infinity | 0.06683 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 3.122090672 | -2.093197618E+01 | -1.153022439E+02 | -6.08601478E+03 | -1.701132267E+04 |
| 4 | 1.146958552 | -1.058502925E+01 | -1.282518274E+02 | -9.575521918E+03 | -6.604802402E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9979 | mm | 0.001 | printed | Second embodiment, Table 2, in text.md |
| magnification | magnification |  | -0.112 |  | 0.0005 | printed | Second embodiment, Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It was calculated from the printed magnification of -0.112.
- The place of the cover glass is not printed. It is put 0.6 behind the lens.
- The conic constant is the printed k minus 1, as the patent says.
- The coefficient A2 is printed "-2.093197618 × 10". It is -20.93 with the power 4, A3 to A5 have
  the powers 6, 8 and 10.
- The table was read by an AI from the text of the patent and traced before it was taken.

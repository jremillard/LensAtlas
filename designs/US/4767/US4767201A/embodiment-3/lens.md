# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-3
- source: US4767201A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.778 | 9.33 | 1.6228 / 57 | element 1 |
| 2 | 48.59 | 3.33 | air |  |
| 3 | 30.54 | 2.67 | 1.84666 / 23.9 | element 2, asphere |
| 4 | 40.528 | 3 | air |  |
| 5 | 43.424 | 5.67 | 1.5927 / 35.3 | element 3 |
| 6 | -37.816 | 18.4 | air |  |
| 7 | -17.458 | 3.33 | 1.6968 / 55.5 | element 4 |
| 8 | -23.851 | 46.97 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.12847E-02 | -1.30628E-05 | 2.363E-07 | 1.68427E-08 | -2.87031E-09 | 1.92758E-11 | 3.38873E-12 | 1.11824E-13 |
| 8 | 0 | 2.91382E-03 | -3.2145E-06 | 6.97411E-07 | -3.00678E-08 | -6.84978E-11 | 1.08261E-11 | 1.00543E-12 | 1.90681E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 46.97 | mm | 0.6 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of the second aspheric surface is misspelled in the patent, but it is surface 8.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.

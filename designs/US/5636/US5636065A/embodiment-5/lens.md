# Triplet for a compact camera, 3 elements, 100 mm, f/2.85

- lens: US5636065A/embodiment-5
- source: US5636065A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 2.85
- half_field_deg: 32.25
- wavelength_um: 0.5876
- reading: AI

## Description

A triplet by Olympus for a compact camera, with the stop behind the lens. 3 elements, 2 aspheric
surfaces. The patent scales it to a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.153 | 11.55 | 1.734 / 51.49 | element 1 |
| 2 | 96.6 | 3.59 | air |  |
| 3 | -102.656 | 2.36 | 1.688 / 31.08 | element 2, asphere |
| 4 | 32.546 | 4.13 | air | asphere |
| 5 | 92.977 | 8 | 1.799 / 42.24 | element 3 |
| 6 | -74.638 | 3.21 | air |  |
| 7 | infinity | 75.644 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.8226E-06 | 2.6221E-09 | -2.3485E-11 | 4.1565E-14 |
| 4 | 0 | 1.4625E-06 | 9.217E-09 | -8.1469E-11 | 1.696E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf | back focal distance |  | 75.644 | mm | 0.076 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals, so the calculated focal length and image distance
  differ from the printed ones by up to 0.2 percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

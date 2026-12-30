# Triplet for a compact camera, 3 elements, 100 mm, f/2.78

- lens: US5636065A/embodiment-1
- source: US5636065A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 2.78
- half_field_deg: 32.35
- wavelength_um: 0.5876
- reading: AI

## Description

A triplet by Olympus for a compact camera, with the stop behind the lens. 3 elements, 1 aspheric
surface. The patent scales it to a focal length of 100.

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
- Half field: 32.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.466 | 10.85 | 1.734 / 51.49 | element 1 |
| 2 | 74.59 | 4.82 | air |  |
| 3 | -86.321 | 2.34 | 1.689 / 31.08 | element 2 |
| 4 | 34.271 | 3.58 | air |  |
| 5 | 90.834 | 6.81 | 1.799 / 42.24 | element 3 |
| 6 | -60.477 | 3.18 | air | asphere |
| 7 | infinity | 77.835 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -4.1866E-07 | 7.1905E-10 | -6.539E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | back focal distance |  | 77.835 | mm | 0.078 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals, so the calculated focal length and image distance
  differ from the printed ones by up to 0.2 percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

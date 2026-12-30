# Triplet for a compact camera, 3 elements, 100 mm, f/2.84

- lens: US5636065A/embodiment-2
- source: US5636065A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 2.84
- half_field_deg: 32.75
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
- Half field: 32.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.319 | 11.51 | 1.734 / 51.49 | element 1 |
| 2 | 59.822 | 4.5 | air |  |
| 3 | -82.013 | 2.37 | 1.688 / 31.08 | element 2 |
| 4 | 35.56 | 3.14 | air |  |
| 5 | 73.398 | 8.08 | 1.799 / 42.24 | element 3, asphere |
| 6 | -61.14 | 3.22 | air |  |
| 7 | infinity | 78.726 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.2175E-07 | 1.2442E-09 | -4.6316E-12 | 2.0141E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | back focal distance |  | 78.726 | mm | 0.079 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals, so the calculated focal length and image distance
  differ from the printed ones by up to 0.2 percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

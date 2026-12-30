# Triplet for a compact camera, 3 elements, 100 mm, f/2.85

- lens: US5636065A/embodiment-6
- source: US5636065A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 2.85
- half_field_deg: 32.6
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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.536 | 11.69 | 1.734 / 51.49 | element 1 |
| 2 | 79.46 | 3.42 | air |  |
| 3 | -90.735 | 2.36 | 1.688 / 31.08 | element 2 |
| 4 | 33.807 | 3.85 | air |  |
| 5 | 97.281 | 6.84 | 1.799 / 42.24 | element 3, asphere |
| 6 | -61.291 | 3.21 | air | asphere |
| 7 | infinity | 78.396 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.1829E-07 | 7.8507E-09 | -5.2193E-11 | 1.6729E-13 |
| 6 | 0 | -5.8482E-07 | 5.58E-09 | -5.0279E-11 | 1.5504E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| bf | back focal distance |  | 78.396 | mm | 0.078 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals, so the calculated focal length and image distance
  differ from the printed ones by up to 0.2 percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

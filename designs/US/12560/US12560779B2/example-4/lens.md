# Mirror telephoto lens, 9 elements, 298.75 mm, f/2.28

- lens: US12560779B2/example-4
- source: US12560779B2
- example: Example 4, in text.md
- type: mirror telephoto lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 298.75
- f_number: 2.28
- half_field_deg: 4.14
- wavelength_um: 0.5876
- reading: AI

## Description

A mirror telephoto lens by Canon from a patent on mirror telephoto lenses. It has 9 elements and 2
aspheric surfaces. The focal length is 298.75 mm at f/2.28, with a half field of 4.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.14 degrees.
- Image: surface 17, plane.

| position | focal length | object distance | d6 | d10 |
|---|---|---|---|---|
| 1 | 298.75 | infinity | 1.76 | 26.48 |
| 2 | not given | 2882.58 | 19.94 | 8.3 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -226.22 | -51.5 | mirror | element 1 |
| 2 | even asphere | -205.541 | 51.5 | mirror | element 2 |
| 3 | sphere | 221.161 | 7.84 | 1.48749 / 70.2 | element 3 |
| 4 | sphere | -67.36 | 0.4 | air |  |
| 5 | sphere | -66.938 | 2.49 | 1.90366 / 31.3 | element 4 |
| 6 | sphere | -100.826 | d6 | air |  |
| 7 | sphere | 631.717 | 3.16 | 1.85478 / 24.8 | element 5 |
| 8 | sphere | -296.661 | 0.92 | air |  |
| 9 | sphere | -187.635 | 2 | 1.48749 / 70.2 | element 6 |
| 10 | sphere | 45.925 | d10 | air |  |
| 11 | sphere | -127.999 | 3.27 | 1.804 / 46.5 | element 7 |
| 12 | sphere | -77.656 | 22.57 | air |  |
| 13 | sphere | -902.695 | 6.77 | 1.48749 / 70.2 | element 8 |
| 14 | sphere | -47.597 | 4.2 | air |  |
| 15 | sphere | -47.606 | 2 | 1.8707 / 40.7 | element 9 |
| 16 | sphere | -154.492 | 33.57 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1 | -3.91046E-10 | -6.37894E-14 |
| 2 | 0 | 3.52117E-08 | -5.58765E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 298.75 | mm | 1.2 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.57 | mm | 0.2 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed. The table prints an
  object distance of -3000 mm. The light is focused on the image plane if that is counted from the
  image plane, so the overall length was taken off.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Retrofocus wide-angle lens, 9 elements, 1 mm, f/2.89

- lens: US5805349A/embodiment-5
- source: US5805349A
- example: Fifth Embodiment in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.0134
- f_number: 2.89
- half_field_deg: 47.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus type lens". It has 9 elements and 1
aspheric surface. The focal length is 1 to 1.0134 mm at f/2.89, with a half field of 47.45 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d4 | d9 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 2.89 | 47.45 | 0.56265 | 0.125 | 1.93777 |
| 2 | 1.003 | 39.3527 | not given | not given | 0.54335 | 0.11535 | 1.96683 |
| 3 | 1.0134 | 9.3881 | not given | not given | 0.48458 | 0.08597 | 2.058319 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.6121 | 0.1062 | 1.840421 / 43.35 | element 1 |
| 2 | 0.7047 | 0.9374 | air | asphere |
| 3 | 3.0865 | 0.2188 | 1.860741 / 23.01 | element 2 |
| 4 | -12.0267 | d4 | air |  |
| 5 | 2.7473 | 0.2188 | 1.4645 / 65.77 | element 3 |
| 6 | -1.9382 | 0.0063 | air |  |
| 7 | 1.1586 | 0.3438 | 1.4645 / 65.77 | element 4 |
| 8 | -0.9912 | 0.125 | 1.796681 / 45.37 | element 5 |
| 9 | 2.5041 | d9 | air |  |
| 10 | infinity | 0.0938 | air | stop |
| 11 | -3.9371 | 0.3125 | 1.796681 / 45.37 | element 6 |
| 12 | 1.3819 | 0.25 | 1.5168 / 64.1 | element 7 |
| 13 | -0.9759 | 0.0063 | air |  |
| 14 | 3.0386 | 0.0625 | 1.80384 / 33.89 | element 8 |
| 15 | 0.9629 | 0.3375 | 1.48749 / 70.41 | element 9 |
| 16 | -1.5346 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8388 | -9.644E-02 | 4.5947E-02 | -8.1773E-02 | 6.6672E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Fifth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.93777 | mm | 0.004 | printed | Fifth Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 1.96694 | mm | 0.003 | printed | Fifth Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 2.05842 | mm | 0.003 | printed | Fifth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1. They are kept here, read as mm.
- Some printed magnifications of near positions (-0.025, -0.1) differ by up to 4 percent from the
  trace; the image distances agree.
- The table was read by an AI from the text of the patent and traced before it was taken.

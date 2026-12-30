# Endoscope objective with zoom, 6 elements, 1.5 to 2.61 mm, f/7.1 to 17.7

- lens: US6252723B1/embodiment-6
- source: US6252723B1
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 2
- object: finite
- focal_length_mm: 1.5 to 2.61
- f_number: 7.1 to 17.7
- half_field_deg: 56.55 to 18.6
- wavelength_um: 0.5876
- reading: AI

## Description

A front lens by Olympus for an endoscope that zooms and focuses on near tissue at the same time. 6
elements, all surfaces spherical, one of them with an index that falls from the axis to the rim
(gradient index). The plates are laser and color filters and the cover glass of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ in the material, where r is the distance from the axis
  in mm. The index does not change along z.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | half field (deg) | d9 | d11 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1.5 | 13.4 | 7.1 | 56.55 | 0.2 | 2.489 | -0.0436 |
| 2 | 2.61 | 2.35 | 17.7 | 18.6 | 2.489 | 0.2 | 0.0281 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88300 / 40.78 | element 1 |
| 2 | 1.0553 | 0.9677 | air |  |
| 3 | infinity | 0.62 | 1.51400 / 75.00 | filter or cover plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.4 | 1.52287 / 59.89 | filter or cover plate |
| 6 | infinity | 0.1 | air |  |
| 7 | infinity | 2.6391 | gradient | element 2 |
| 8 | -2.6614 | 0.1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -4.1954 | 0.35 | 1.88300 / 40.76 | element 3 |
| 11 | 4.2915 | d11 | air |  |
| 12 | 4.4231 | 0.9 | 1.51633 / 64.14 | element 4 |
| 13 | -3.8049 | 0.05 | air |  |
| 14 | 3.6296 | 1 | 1.51633 / 64.14 | element 5 |
| 15 | -6.0097 | 0.2818 | air |  |
| 16 | -3.3067 | 1.6846 | 1.84666 / 23.78 | element 6 |
| 17 | infinity | 2.794 | air |  |
| 18 | infinity | 2.1 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 0.98 | 1.51633 / 64.14 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -4.0000E-02 | -1.0542E-03 |
| 1 | 0.6563 | 1.64567 | -3.9960E-02 | -1.0531E-03 |
| 1 | 0.4861 | 1.66011 | -4.0093E-02 | -1.0566E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.5 | mm | 0.0105 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 2.61 | mm | 0.0183 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sensor lies on the last surface. The calculated image is -0.044 and 0.028 mm behind it at the
  two positions. The patent gives an image height of 1.205 mm.
- Traced with the gradient (the rod cut into 24 slices): focal length 1.502 and 2.610 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

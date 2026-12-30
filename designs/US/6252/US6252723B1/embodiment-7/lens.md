# Endoscope objective with zoom, 5 elements, 1.46 to 2.76 mm, f/7.1 to 16.5

- lens: US6252723B1/embodiment-7
- source: US6252723B1
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 2
- object: finite
- focal_length_mm: 1.46 to 2.76
- f_number: 7.1 to 16.5
- half_field_deg: 56.45 to 20.55
- wavelength_um: 0.5876
- reading: AI

## Description

A front lens by Olympus for an endoscope that zooms and focuses on near tissue at the same time. 5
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | half field (deg) | d11 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1.46 | 13.4 | 7.1 | 56.45 | 0.3 | 2.03085 | -0.0262 |
| 2 | 2.76 | 2.35 | 16.5 | 20.55 | 2.03085 | 0.3 | 0.0441 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88300 / 40.78 | element 1 |
| 2 | 0.7822 | 0.5642 | air |  |
| 3 | infinity | 0.62 | 1.51400 / 75.00 | filter or cover plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.4 | 1.52287 / 59.89 | filter or cover plate |
| 6 | infinity | 0.05 | air |  |
| 7 | infinity | 0.6449 | 1.51742 / 52.43 | element 2 |
| 8 | -1.6249 | 0.05 | air |  |
| 9 | 5.2248 | 0.5 | 1.51633 / 64.14 | element 3 |
| 10 | -2.6718 | 0.05 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -3.2106 | 0.3 | 1.88300 / 40.76 | element 4 |
| 13 | 3.7268 | d13 | air |  |
| 14 | 5.1723 | 5.2987 | gradient | element 5 |
| 15 | infinity | 2.9044 | air |  |
| 16 | infinity | 2.1 | 1.51633 / 64.14 | filter or cover plate |
| 17 | infinity | 0.98 | 1.51633 / 64.14 | filter or cover plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -2.0000E-02 | 3.6899E-04 |
| 1 | 0.6563 | 1.69475 | -2.0060E-02 | 3.6899E-04 |
| 1 | 0.4861 | 1.71225 | -1.9860E-02 | 3.6899E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.46 | mm | 0.0102 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 2.76 | mm | 0.0193 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sensor lies on the last surface. The calculated image is -0.026 and 0.044 mm behind it at the
  two positions. The patent gives an image height of 1.205 mm.
- Traced with the gradient (the rod cut into 24 slices): focal length 1.459 and 2.758 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

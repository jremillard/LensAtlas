# Macro lens, f/2.8, 12 elements, to life size, embodiment 5

- lens: US6891684B2/embodiment-5
- source: US6891684B2
- example: Fifth Numerical Embodiment in text.md
- type: macro lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 35.638 to 51.595
- f_number: 2.8
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Image taking lens system". It has 12
elements with spherical surfaces only. The focal length is 35.638 to 51.595 mm at f/2.8, with a half
field of 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d7 | d12 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 51.595 | infinity | 2.8 | 11.5 | 1.96208 | 8.04793 | 22.04871 | 0.80749 | 41.6242 |
| 2 | 42.043 | 94.672 | not given | not given | 4.970468 | 5.039448 | 10.95185 | 11.9044 | 41.62515 |
| 3 | 35.638 | 47.292 | not given | not given | 9.207935 | 0.802418 | 0.804663 | 22.05156 | 41.62549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.25994 | 2 | 1.806098 / 40.92 | element 1 |
| 2 | 21.42281 | 9.71656 | air |  |
| 3 | 184.06695 | 4 | 1.806098 / 40.92 | element 2 |
| 4 | -54.01108 | 0.15 | air |  |
| 5 | 27.77456 | 3.5 | 1.696797 / 55.53 | element 3 |
| 6 | -209.01663 | 1.85 | 1.84666 / 23.78 | element 4 |
| 7 | 111.5102 | d7 | air |  |
| 8 | -499.73309 | 1.4 | 1.834807 / 42.72 | element 5 |
| 9 | 28.82495 | 4.04915 | air |  |
| 10 | -30.01746 | 1.4 | 1.603112 / 60.64 | element 6 |
| 11 | 34.90119 | 6.5 | 1.785896 / 44.2 | element 7 |
| 12 | -26.33523 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 841.21561 | 3 | 1.603112 / 60.64 | element 8 |
| 15 | -50.93167 | 0.15003 | air |  |
| 16 | 60.02894 | 5 | 1.603112 / 60.64 | element 9 |
| 17 | -35.42829 | 1.8 | 1.84666 / 23.78 | element 10 |
| 18 | -311.03709 | d18 | air |  |
| 19 | 78.61014 | 1.5 | 1.719995 / 50.22 | element 11 |
| 20 | 26.64005 | 2.24373 | air |  |
| 21 | 26.92617 | 3 | 1.717362 / 29.5 | element 12 |
| 22 | 34.61848 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | Fifth Numerical Embodiment in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.005 | printed | Fifth Numerical Embodiment in text.md |
| bf_3 | image distance | position 3, object at the distance that gives the magnification -1 | 41.62772 | mm | 0.03 | printed | Fifth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of every embodiment says f = 50. The table gives 51.59 mm for a distant object, so 50
  is a nominal value and is not compared.
- The patent does not print the object distances of positions 2 and 3. They were calculated from the
  printed magnifications.
- Check: the image lies 125.75, 125.75 and 125.75 mm behind surface 1 at the three positions, so the
  film stays in place, and at life size its distance from the last surface is the printed 41.6277
  mm. The last lens unit stands still or nearly so.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Macro lens, f/2.8, 12 elements, to life size, embodiment 2

- lens: US6891684B2/embodiment-2
- source: US6891684B2
- example: Second Numerical Embodiment in text.md
- type: macro lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 38.063 to 51.544
- f_number: 2.8
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Image taking lens system". It has 12
elements with spherical surfaces only. The focal length is 38.063 to 51.544 mm at f/2.8, with a half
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
| 1 | 51.544 | infinity | 2.8 | 11.5 | 1.93447 | 8.89367 | 21.84553 | 0.6946 | 41.44366 |
| 2 | 44.959 | 100.732 | not given | not given | 5.177822 | 5.650107 | 9.013635 | 9.27902 | 45.68788 |
| 3 | 38.063 | 52.219 | not given | not given | 9.496911 | 1.331522 | 0.461018 | 22.07905 | 41.45105 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.50498 | 2 | 1.806098 / 40.92 | element 1 |
| 2 | 23.71183 | 9.83233 | air |  |
| 3 | 94.52845 | 4 | 1.806098 / 40.92 | element 2 |
| 4 | -59.83555 | 0.15 | air |  |
| 5 | 25.98714 | 3.5 | 1.696797 / 55.53 | element 3 |
| 6 | -3741.26955 | 1.85 | 1.84666 / 23.78 | element 4 |
| 7 | 64.68535 | d7 | air |  |
| 8 | 16401.70439 | 1.4 | 1.834807 / 42.72 | element 5 |
| 9 | 24.14979 | 3.72463 | air |  |
| 10 | -26.17439 | 1.4 | 1.603112 / 60.64 | element 6 |
| 11 | 29.02264 | 6.5 | 1.785896 / 44.2 | element 7 |
| 12 | -27.53037 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 295.43121 | 3 | 1.603112 / 60.64 | element 8 |
| 15 | -44.27573 | 0.15003 | air |  |
| 16 | 52.38671 | 5 | 1.603112 / 60.64 | element 9 |
| 17 | -40.74572 | 1.8 | 1.84666 / 23.78 | element 10 |
| 18 | 1303.01099 | d18 | air |  |
| 19 | 77.63608 | 1.5 | 1.719995 / 50.22 | element 11 |
| 20 | 25.91181 | 2.12469 | air |  |
| 21 | 27.39389 | 3 | 1.717362 / 29.5 | element 12 |
| 22 | 39.60108 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | Second Numerical Embodiment in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.005 | printed | Second Numerical Embodiment in text.md |
| bf_3 | image distance | position 3, object at the distance that gives the magnification -1 | 41.45224 | mm | 0.03 | printed | Second Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of every embodiment says f = 50. The table gives 51.54 mm for a distant object, so 50
  is a nominal value and is not compared.
- The patent does not print the object distances of positions 2 and 3. They were calculated from the
  printed magnifications.
- Check: the image lies 125.74, 125.74 and 125.75 mm behind surface 1 at the three positions, so the
  film stays in place, and at life size its distance from the last surface is the printed 41.4522
  mm. In between the last lens unit moves too.
- The table was read by an AI from the text of the patent and traced before it was taken.

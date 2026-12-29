# Mirror lens for a copying machine, 1:1, F/6, example 2

- lens: US4385809A/example-2
- source: US4385809A
- example: Example 2, in text.md
- type: copying lens
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.0
- half_field_deg: 28.0
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A half lens for copying a page at its own size, by Konishiroku (Konica). The back of the last lens
is a mirror, so the light goes through the three lenses twice and three lenses do the work of six.
The patent gives the dimensions for a focal length of 1; they are taken as mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.893989 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 0.2372 | 0.0323 | 1.58913/61.1 |  |
| 2 | sphere | 1.0414 | 0.008 | air |  |
| 3 | sphere | -3.724 | 0.0154 | 1.67003/47.3 |  |
| 4 | sphere | 0.2611 | 0.0423 | air |  |
| 5 | sphere | 0.5872 | 0.0169 | 1.54072/47.2 |  |
| 6 | sphere | -5.969 | -0.0169 | mirror | stop, reflecting back of the last lens |
| 7 | sphere | 0.5872 | -0.0423 | air | way back |
| 8 | sphere | 0.2611 | -0.0154 | 1.67003/47.3 | way back |
| 9 | sphere | -3.724 | -0.008 | air | way back |
| 10 | sphere | 1.0414 | -0.0323 | 1.58913/61.1 | way back |
| 11 | sphere | 0.2372 | -1.893989 | air | way back |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |
| magnification | magnification |  | -1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the reflecting surface. The text does not name a stop, but only there is the light path
  symmetric.
- Object distance and last thickness: calculated for the magnification 1:1 of the text.
- The table was read by an AI from the text of the patent and traced before it was taken.

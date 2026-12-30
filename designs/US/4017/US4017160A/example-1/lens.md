# Copier lens 482.6 mm, F/16, 1:1, with prisms that stretch the image in one direction

- lens: US4017160A/example-1
- source: US4017160A
- example: the only table
- type: copying lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 16
- half_field_deg: 21.54
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for copying at about natural size. Four elements make the light parallel, two pairs of prisms
lie around the stop, and four elements form the image. Turning the prisms makes the image narrower
in one direction, down to 0.92 times. The table is for the position without this effect. By 3M.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 900.4 from surface 1.
- Stop: surface 10.
- Aperture: 21.83 mm diameter at the stop.
- Fields, object height in mm, in y: 0, 190.5, 381.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96 | 22.66 | 1.589 / 61.27 |  |
| 2 | -301 | 5.8 | 1.548 / 45.75 |  |
| 3 | 90.9 | 7.39 | air |  |
| 4 | 145.812 | 4.5 | 1.740 / 28.20 |  |
| 5 | 58.25 | 1.39 | air |  |
| 6 | 61.303 | 6.5 | 1.755 / 27.58 |  |
| 7 | 166.3 | 7.94 | air |  |
| 8 | infinity | 6.6 | 1.589 / 61.27 | prism |
| 9 | infinity | 4.1 | 1.620 / 36.37 | prism |
| 10 | infinity | 6.2 | air | aperture stop |
| 11 | infinity | 5.44 | 1.620 / 36.37 | prism |
| 12 | infinity | 8.6 | 1.589 / 61.27 | prism |
| 13 | infinity | 6.38 | air |  |
| 14 | -166.3 | 6.5 | 1.755 / 27.58 |  |
| 15 | -61.303 | 1.39 | air |  |
| 16 | -58.25 | 4.5 | 1.740 / 28.20 |  |
| 17 | -145.812 | 7.39 | air |  |
| 18 | -90.9 | 5.8 | 1.548 / 45.75 |  |
| 19 | 301 | 22.66 | 1.589 / 61.27 |  |
| 20 | -96 | 892.6208 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 482.6 | mm | 4 | printed | text, paragraph (4) |
| magnification | magnification | object at 900.4 mm | -1 |  | 0.03 | printed | text, paragraph (10) |
| track | distance from object to image |  | 1942.5 | mm | 8 | printed | text, paragraph (4) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the patent a plus sign means a convex face of the element and a minus sign a concave face, so
  the rear face of every element has the opposite sign here.
- The prisms are given here as flat plates. The patent prints no wedge angle. It says that in the
  position without stretching surface 12 of the front prism and surface 13 of the rear prism are
  each tilted by 2.275 degrees, and at 0.92 times by 10.135 and 15.749 degrees.
- Other printed settings: at magnification 0.8 the object is about 1021 mm in front of the lens and
  the image 1967 mm from the object, at 1.2 about 820 and 1960 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Wide projection television lens with 4 lenses, 65.5 mm F/1.05

- lens: US4699476A/table-4
- source: US4699476A
- example: Table IV, FIG. 5, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 65.5
- f_number: 1.05
- half_field_deg: 35.0
- wavelength_um: 0.525
- reading: AI

## Description

A very wide lens that throws the picture of a cathode ray tube on the screen of a television set
from behind, by Philips. It has three lenses that collect the light and a strong hollow one close to
the tube that flattens the field. Three surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 525 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant e = 1 + K. K here is smaller by 1.

## System

- Object at a distance of 684 from surface 1.
- Stop: not given in the text. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image: surface 10, sphere with the radius -600.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.8 | 3 | 1.5727 |  |
| 2 | 146.6 | 22.23 | air | asphere |
| 3 | 89.3 | 26.66 | 1.5727 |  |
| 4 | -129.3 | 4.23 | air |  |
| 5 | 509.5 | 29.29 | 1.5727 | asphere |
| 6 | -86.6 | 41.38 | air |  |
| 7 | -38.2 | 5 | 1.5727 | asphere |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 6 | 1.52 | face plate of the tube |
| 10 | -600 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 9.862E-07 | 3.505E-10 | 1.398E-14 | 0 |
| 5 | 0 | -4.952E-07 | -1.777E-12 | -6.372E-14 | 0 |
| 7 | -0.2256 | 0 | -6.854E-10 | 1.054E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 65.5 | mm | 0.262 | printed | table header |
| magnification | magnification | screen at the printed throw | -0.10811 |  | 0.0015 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that it lies close to the weak first lens. The space behind that lens,
  surface 2, is taken.
- The patent prints the magnification as 9.25, from the tube to the screen. Here the light comes
  from the screen.
- The object is the screen. Its distance is the printed throw. The patent does not say from where it
  is measured; surface 1 is taken.
- Radius 5: printed as -509.5, but the curvature of the same surface as +0.001963. With +509.5 the
  printed focal length, magnification and place of the picture follow.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 65.10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

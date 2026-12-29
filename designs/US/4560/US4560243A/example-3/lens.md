# Symmetrical lens for making printing plates, F/11, 42 degrees

- lens: US4560243A/example-3
- source: US4560243A
- example: Example 3, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 11
- half_field_deg: 21.0
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens for printing shops, by Nikon. The second half is the mirror image of the first
half, so it copies in natural size without distortion. Instead of the second half one can also put a
mirror at the stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 192.6471 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.02273.
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.855 | 2.095 | 1.60311 / 60.7 |  |
| 2 | 33.941 | 0.851 | 1.55115 / 49.6 |  |
| 3 | 10.874 | 2.399 | air |  |
| 4 | 18.635 | 1.074 | 1.51680 / 64.1 |  |
| 5 | 24.497 | 1.309 | air |  |
| 6 | infinity | 1.309 | air | stop |
| 7 | -24.497 | 1.074 | 1.51680 / 64.1 |  |
| 8 | -18.635 | 2.399 | air |  |
| 9 | -10.874 | 0.851 | 1.55115 / 49.6 |  |
| 10 | -33.941 | 2.095 | 1.60311 / 60.7 |  |
| 11 | -12.855 | 192.6471 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints only the first half. The second half is its mirror image, as the text says.
- Object: its distance is not printed. It is calculated for the magnification -1, for which a
  symmetrical lens is made.
- Aperture: the printed F-number for a far object. At natural size the cone is half as wide.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Symmetrical lens for making printing plates, F/10, 46 degrees

- lens: US4560243A/example-2
- source: US4560243A
- example: Example 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 10
- half_field_deg: 23.0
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

- Object at a distance of 191.1686 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.025.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.786 | 2.59 | 1.5891 / 61.2 |  |
| 2 | 25.257 | 0.891 | 1.5512 / 49.6 |  |
| 3 | 10.759 | 2.589 | air |  |
| 4 | 19.098 | 1.02 | 1.4978 / 82.3 |  |
| 5 | 26.864 | 1.927 | air |  |
| 6 | infinity | 1.927 | air | stop |
| 7 | -26.864 | 1.02 | 1.4978 / 82.3 |  |
| 8 | -19.098 | 2.589 | air |  |
| 9 | -10.759 | 0.891 | 1.5512 / 49.6 |  |
| 10 | -25.257 | 2.59 | 1.5891 / 61.2 |  |
| 11 | -12.786 | 191.1687 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Example 2 |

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

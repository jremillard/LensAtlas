# Spectacle telescope 6 times with a mirror and a corner reflector

- lens: US4097141A/table-1
- source: US4097141A
- example: TABLE I (FIG. 2)
- type: afocal telescope
- elements: 9
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 3.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very short telescope that can be worn like glasses. A hollow mirror with a hole throws the light
back to a small glass corner in the middle of the front window. The corner sends it through the hole
into an eyepiece of five lenses. The corner also turns the picture upright.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 25.4.
- Half field: 3 degrees. The text prints the field of view as 6 degrees.
- Image plane: none, the light leaves parallel. The picture is seen with the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.54 | 1.51872 / 63.96 | window |
| 2 | sphere | infinity | 27.92476 | air |  |
| 3 | sphere | -127.48006 | -27.92476 | mirror | primary mirror |
| 4 | sphere | infinity | 0 | mirror | corner reflector |
| 5 | sphere | infinity | 26.06548 | 1.51872 / 63.96 | corner reflector, glass path |
| 6 | sphere | infinity | 22.59838 | air |  |
| 7 | sphere | -10.99058 | 1.02108 | 1.72311 / 29.29 |  |
| 8 | sphere | 8.68172 | 4.2037 | 1.62286 / 60.08 |  |
| 9 | sphere | -9.95426 | 0.04826 | air |  |
| 10 | sphere | -241.6302 | 2.81178 | 1.62286 / 60.08 |  |
| 11 | sphere | -16.29664 | 0.04826 | air |  |
| 12 | sphere | 59.6646 | 2.8829 | 1.53317 / 61.92 |  |
| 13 | sphere | -11.36904 | 1.15062 | 1.76859 / 26.31 |  |
| 14 | sphere | -13.91666 | 0 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification |  | 6 |  | 0.05 | printed | TABLE I |
| afocal | angle of a ray that enters parallel to the axis at the height 1 mm, after the lens |  | 0 | rad | 1e-05 | printed | text (36): the system is afocal |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- In the table of the patent each row holds the distance and the glass in front of the surface, not
  behind it.
- The corner reflector (three faces at right angles) is given here as a flat mirror and a block of
  glass, as in the patent. The three faces also turn the picture by 180 degrees, which this table
  does not show: with it the picture is upright.
- The mirror has a hole, and the corner reflector covers the middle of the beam. The text gives no
  diameters for this example.
- US4266849A is from the same family and has the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser beam shaper of two aspheric lenses in low-dispersion glass, 546 nm

- lens: US6879448B2/table-2
- source: US6879448B2
- example: Table 2 in text.md
- type: laser beam shaper
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.546
- reading: AI

## Description

Two lenses by IBM that change the brightness across a laser beam without loss: the beam comes in
bright in the middle and leaves evenly bright, still parallel. Here they are of S-FPL53.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices of the glasses are in the table below. They come from the data sheets of the makers;
  the patent prints only the names.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.11.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | S-FPL53 | beam shaper, first lens |
| 2 | infinity | 150 | air | asphere |
| 3 | infinity | 5 | S-FPL53 | beam shaper, second lens, asphere |
| 4 | infinity | 10 | air |  |

The glasses are named as in the patent.

| material | 0.45 um | 0.532 um | 0.546 um | 0.58756 um | 0.656 um |
|---|---|---|---|---|---|
| S-FPL53 | 1.443642 | 1.440286 | 1.439856 | 1.438750 | 1.437338 |

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.240493E-02 | 6.880355E-04 | -3.795033E-05 | 1.178546E-06 | -1.200582E-08 | -1.480068E-10 | 0 |
| 3 | 0 | 1.147164E-02 | 1.797478E-05 | 1.488491E-05 | -3.057996E-06 | 3.604682E-07 | -1.847298E-08 | 3.380208E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| leaving_angle | angle of a leaving ray to the axis | ray parallel to the axis at height 2 mm, wavelength 0.546 um | 0 | mrad | 0.12 | printed | text: the beam leaves parallel, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Each aspheric lens is 5 mm thick, as the text says. The flat faces look outwards.
- The light between the two aspheric faces crosses the axis.
- Proof: rays of all heights up to 4 mm leave parallel to the axis within 0.08 mrad at 546 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser beam shaper of two aspheric lenses in fused silica, 532 nm

- lens: US6879448B2/table-1
- source: US6879448B2
- example: Table 1 in text.md
- type: laser beam shaper
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.532
- reading: AI

## Description

Two lenses by IBM that change the brightness across a laser beam without loss: the beam comes in
bright in the middle and leaves evenly bright, still parallel. Here they are of fused silica.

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
| 1 | infinity | 5 | SiO2 | beam shaper, first lens |
| 2 | infinity | 150 | air | asphere |
| 3 | infinity | 5 | SiO2 | beam shaper, second lens, asphere |
| 4 | infinity | 10 | air |  |

SiO2 is fused silica.

| material | 0.45 um | 0.532 um | 0.546 um | 0.58756 um | 0.656 um |
|---|---|---|---|---|---|
| SiO2 | 1.465566 | 1.460706 | 1.460081 | 1.458464 | 1.456374 |

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.137505E-02 | 6.35478E-04 | -2.658736E-05 | -9.637925E-07 | 2.307553E-07 | -1.553485E-08 | 5.043081E-10 | -6.637931E-12 |
| 3 | 0 | 1.094181E-02 | 3.380964E-05 | 5.320188E-06 | -6.552913E-07 | 3.556669E-08 | 5.469871E-09 | -5.732156E-10 | 1.405458E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| leaving_angle | angle of a leaving ray to the axis | ray parallel to the axis at height 2 mm, wavelength 0.532 um | 0 | mrad | 0.12 | printed | text: the beam leaves parallel, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Each aspheric lens is 5 mm thick, as the text says. The flat faces look outwards.
- The light between the two aspheric faces crosses the axis.
- Proof: rays of all heights up to 4 mm leave parallel to the axis within 0.07 mrad at 532 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.

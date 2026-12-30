# Laser beam shaper with an achromatizer of four separate lenses

- lens: US6879448B2/table-6
- source: US6879448B2
- example: Table 6 with Table 1 in text.md
- type: laser beam shaper
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.532
- reading: AI

## Description

Two lenses by IBM that change the brightness across a laser beam without loss: the beam comes in
bright in the middle and leaves evenly bright, still parallel. At other colors than the design
wavelength the beam would no longer be parallel. The lenses behind it, the achromatizer, correct
that from 450 to 656 nm.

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
| 2 | infinity | 148.2 | air | asphere |
| 3 | infinity | 5 | SiO2 | beam shaper, second lens, asphere |
| 4 | infinity | 10 | air |  |
| 5 | -15.52178 | 6.000084 | S-NPH1 | achromatizer |
| 6 | -10.60849 | 2.034933 | air |  |
| 7 | -8.808905 | 5.408229 | S-LAL10 |  |
| 8 | -19.26865 | 16.00001 | air |  |
| 9 | 10.41951 | 3.697516 | C04-64 |  |
| 10 | -197.273 | 2.444028 | air |  |
| 11 | -23.24242 | 1.499971 | S-TIH53 |  |
| 12 | 20.31206 | 10 | air |  |

SiO2 is fused silica.

| material | 0.45 um | 0.532 um | 0.546 um | 0.58756 um | 0.656 um |
|---|---|---|---|---|---|
| SiO2 | 1.465566 | 1.460706 | 1.460081 | 1.458464 | 1.456374 |
| S-NPH1 | 1.848521 | 1.819809 | 1.816450 | 1.808095 | 1.798042 |
| S-LAL10 | 1.735396 | 1.724753 | 1.723416 | 1.719995 | 1.715685 |
| C04-64 | 1.613185 | 1.606252 | 1.605369 | 1.603110 | 1.600283 |
| S-TIH53 | 1.886939 | 1.858423 | 1.855057 | 1.846660 | 1.836522 |

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.137505E-02 | 6.35478E-04 | -2.658736E-05 | -9.637925E-07 | 2.307553E-07 | -1.553485E-08 | 5.043081E-10 | -6.637931E-12 |
| 3 | 0 | 1.094181E-02 | 3.380964E-05 | 5.320188E-06 | -6.552913E-07 | 3.556669E-08 | 5.469871E-09 | -5.732156E-10 | 1.405458E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| leaving_angle_450 | angle of a leaving ray to the axis | ray parallel to the axis at height 2 mm, wavelength 0.45 um | 0 | mrad | 0.4 | printed | text: the beam leaves parallel, text.md |
| leaving_angle_532 | angle of a leaving ray to the axis | ray parallel to the axis at height 2 mm, wavelength 0.532 um | 0 | mrad | 0.4 | printed | text: the beam leaves parallel, text.md |
| leaving_angle_656 | angle of a leaving ray to the axis | ray parallel to the axis at height 2 mm, wavelength 0.656 um | 0 | mrad | 0.4 | printed | text: the beam leaves parallel, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The achromatizer of Table 6 works only together with the beam shaper of Table 1, so both are
  listed as one system. The distance between the two aspheric faces is 148.2 mm and the distance
  from the shaper to the achromatizer 10 mm, both from the text.
- Each aspheric lens is 5 mm thick, as the text says. The flat faces look outwards.
- The light between the two aspheric faces crosses the axis.
- Proof: rays of all heights up to 4 mm leave parallel to the axis within 0.34 / 0.34 / 0.35 mrad at
  450 / 532 / 656 nm.
- The glass C04-64 is one of Corning with the number 604-64. Its index here was calculated from n =
  1.60311 and the Abbe number 64.0. The wavefront is very sensitive to it: 0.001 more makes an error
  of 0.6 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser beam shaper with an achromatizer of three cemented lenses

- lens: US6879448B2/table-4
- source: US6879448B2
- example: Table 4 with Table 1 in text.md
- type: laser beam shaper
- elements: 5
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
| 2 | infinity | 148 | air | asphere |
| 3 | infinity | 5 | SiO2 | beam shaper, second lens, asphere |
| 4 | infinity | 10 | air |  |
| 5 | -171.4204 | 4.38137 | LAK21 | achromatizer |
| 6 | -5.121821 | 1.499976 | C38-42 |  |
| 7 | 14.60141 | 6.000017 | S-TIH13 |  |
| 8 | 199.333 | 10 | air |  |

SiO2 is fused silica.

| material | 0.45 um | 0.532 um | 0.546 um | 0.58756 um | 0.656 um |
|---|---|---|---|---|---|
| SiO2 | 1.465566 | 1.460706 | 1.460081 | 1.458464 | 1.456374 |
| LAK21 | 1.651835 | 1.644032 | 1.643042 | 1.640495 | 1.637253 |
| C38-42 | 1.653831 | 1.642764 | 1.641355 | 1.637750 | 1.633238 |
| S-TIH13 | 1.770686 | 1.749582 | 1.747067 | 1.740769 | 1.733114 |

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

- The achromatizer of Table 4 works only together with the beam shaper of Table 1, so both are
  listed as one system. The distance between the two aspheric faces is 148 mm and the distance from
  the shaper to the achromatizer 10 mm, both from the text.
- Each aspheric lens is 5 mm thick, as the text says. The flat faces look outwards.
- The light between the two aspheric faces crosses the axis.
- Proof: rays of all heights up to 4 mm leave parallel to the axis within 0.28 / 0.39 / 0.72 mrad at
  450 / 532 / 656 nm.
- The glass C38-42 is one of Corning with the number 638-42. Its index here was calculated from n =
  1.63775 and the Abbe number 42.4. The wavefront is very sensitive to it: 0.001 more makes an error
  of a wave.
- LAK21 is taken as N-LAK21 of Schott.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Freeform prism for a headset, one element, 15 mm, f/1.9, second design

- lens: US9239453B2/example-2
- source: US9239453B2
- example: second design, tables 6, 7 and 9
- type: headset eyepiece
- elements: 1
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 1.875
- half_field_deg: 26.75
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a see-through headset, by the University of Arizona and others, from the patent
"Optical see-through free-form head-mounted display". One wedge-shaped piece of acrylic does all the
work. Traced from the eye to the display, the light goes in through the first surface, is reflected
at the second, is totally reflected at the first, and goes out through the third. All three are XY
polynomials up to order 10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 1, the exit pupil at the eye.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (22.5, 0), (0, 16), (0, -16), (22.5, 16), (22.5,
  -16).
- Wavelengths: 0.4861, 0.5461, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.18 | air | stop, exit pupil |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 197.728421455 | 0 | 1.492 / 57.2 | entry, surface 1 in the patent |
| 4 | coordinate break |  | 4.47 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | 98.7260193473 | 0 | mirror | reflection, surface 2 in the patent |
| 7 | coordinate break |  | -4.47 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 197.728421455 | 0 | mirror | total reflection, surface 1 in the patent |
| 10 | coordinate break |  | 4.17 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | -7.3507753839 | 0 | air | exit, surface 3 in the patent |
| 13 | coordinate break |  | 1.661 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | -1.00000000000000E+00 | -1.00000000000000E+00 | -1.00000000000000E+00 | -1.00000000000000E+00 |
| x^2 y^0 | -1.06569604270328E-02 | -1.98880360585134E-02 | -1.06569604270328E-02 | 4.02243465863783E-02 |
| x^0 y^2 | -1.68658939805653E-03 | -1.19385116890299E-02 | -1.68658939805653E-03 | -2.13980634999507E-02 |
| x^2 y^1 | 6.91090618400814E-05 | 9.33625592200568E-06 | 6.91090618400814E-05 | -3.01138835536447E-03 |
| x^0 y^3 | 2.20768710346282E-04 | -2.29081872204714E-04 | 2.20768710346282E-04 | -2.02440549644019E-02 |
| x^4 y^0 | -6.83962391749639E-06 | -2.78401802376246E-06 | -6.83962391749639E-06 | -4.47796835910435E-04 |
| x^2 y^2 | -3.05668325239866E-05 | -1.72926734056902E-05 | -3.05668325239866E-05 | 3.77675855322595E-03 |
| x^0 y^4 | -1.36336411152319E-05 | -1.96766859030307E-05 | -1.36336411152319E-05 | 4.80144970995529E-03 |
| x^4 y^1 | 8.58870602989718E-07 | -3.48208722714691E-07 | 8.58870602989718E-07 | 4.02927533244600E-05 |
| x^2 y^3 | 2.59849465399784E-07 | 2.19795381577235E-06 | 2.59849465399784E-07 | 5.39169467243012E-05 |
| x^0 y^5 | 1.30586738289348E-06 | 2.43633240996974E-06 | 1.30586738289348E-06 | 5.53544127253446E-04 |
| x^6 y^0 | 2.43871462953907E-07 | 3.17005397026433E-08 | 2.43871462953907E-07 | 1.11280354729252E-05 |
| x^4 y^2 | -2.17171575262769E-07 | -8.43008544990865E-09 | -2.17171575262769E-07 | -4.80012193062278E-05 |
| x^2 y^4 | -1.09469718343971E-07 | -3.80934245038872E-08 | -1.09469718343971E-07 | -1.26051539656191E-04 |
| x^0 y^6 | -1.27848463353098E-07 | 6.91418873061873E-08 | -1.27848463353098E-07 | -1.73588932255855E-04 |
| x^6 y^1 | -2.17215958916219E-10 | -5.29841934213626E-09 | -2.17215958916219E-10 | -8.79779758365947E-07 |
| x^4 y^3 | 1.17052458860851E-08 | 8.21084328918049E-09 | 1.17052458860851E-08 | 3.02147026981469E-06 |
| x^2 y^5 | 9.68888754082781E-09 | -7.97369765852189E-09 | 9.68888754082781E-09 | -3.77643718632961E-06 |
| x^0 y^7 | 3.27432053769373E-09 | -1.04667540576694E-08 | 3.27432053769373E-09 | -3.76456044984959E-06 |
| x^8 y^0 | -7.15087135594710E-10 | 1.58107927123443E-10 | -7.15087135594710E-10 | -1.15675211759524E-07 |
| x^6 y^2 | 8.37241810688380E-11 | 2.50870549731047E-10 | 8.37241810688380E-11 | 2.78655613640253E-07 |
| x^4 y^4 | 3.08448109642484E-10 | -7.25055775891319E-10 | 3.08448109642484E-10 | 9.84349649743337E-07 |
| x^2 y^6 | 4.69822713757874E-10 | -3.40656761505412E-10 | 4.69822713757874E-10 | 2.49702108607953E-06 |
| x^0 y^8 | 3.74205140407221E-11 | -9.66678413418157E-10 | 3.74205140407221E-11 | 2.58861741885522E-06 |
| x^8 y^1 | -6.76193659551364E-11 | 1.12952194048511E-11 | -6.76193659551364E-11 | 6.03461822581042E-09 |
| x^6 y^3 | 2.52161603900163E-11 | -7.04825907294106E-11 | 2.52161603900163E-11 | -1.70606513975964E-08 |
| x^4 y^5 | -1.74613643937042E-10 | 6.33946672763876E-11 | -1.74613643937042E-10 | -1.33127271883197E-08 |
| x^2 y^7 | -4.02373533060283E-11 | 6.52431095363973E-11 | -4.02373533060283E-11 | 4.80199259903842E-08 |
| x^0 y^9 | -1.51494734534747E-12 | 1.16444692674563E-10 | -1.51494734534747E-12 | -2.98879732404454E-08 |
| x^10 y^0 | -2.04692546379699E-13 | -9.55272275007493E-13 | -2.04692546379699E-13 | 4.69852812284116E-10 |
| x^8 y^2 | 1.27850873405047E-12 | 1.26785440782157E-12 | 1.27850873405047E-12 | -5.85068948593321E-10 |
| x^6 y^4 | 3.62506934749027E-12 | 2.65220449427970E-12 | 3.62506934749027E-12 | -3.00944950467783E-09 |
| x^4 y^6 | 6.19013257835136E-12 | -2.60617377673244E-12 | 6.19013257835136E-12 | -5.78412894302924E-09 |
| x^2 y^8 | 5.47840265443679E-13 | -1.51560477272646E-12 | 5.47840265443679E-13 | -2.34559082177138E-08 |
| x^0 y^10 | -8.21677804323237E-15 | -3.02669599955700E-12 | -8.21677804323237E-15 | -1.17892981297852E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -4 | -6.04937 | 0 | 0 | decenter first |
| 4 | 0 | 4 | 6.04937 | 0 | 0 | tilts first |
| 5 | 0 | -3.2 | 26.4722 | 0 | 0 | decenter first |
| 7 | 0 | 3.2 | -26.4722 | 0 | 0 | tilts first |
| 8 | 0 | -4 | -6.04937 | 0 | 0 | decenter first |
| 10 | 0 | 4 | 6.04937 | 0 | 0 | tilts first |
| 11 | 0 | 16.044 | -53.2281 | 0 | 0 | decenter first |
| 13 | 0 | -16.044 | 53.2281 | 0 | 0 | tilts first |
| 14 | 0 | 17.978 | -49.247 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | chief ray height at the image, x | field (22.5, 0) | 6.35 | mm | 0.2 | printed | table 1: half of the width of the display |
| hy | chief ray height at the image, y | field (0, 16) | 4.5 | mm | 0.2 | printed | table 1: half of the height of the display |

## Printed but not compared

- MTF and distortion plots of the prism. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The whole field is sharp to 0.02 to 0.1 mm at the full pupil of 8 mm, and it fills the
  display of 12.7 x 9.0 mm.
- The patent gives the place and tilt of each surface in axes with the exit pupil as their origin. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here. Each
  surface stands between two coordinate breaks, and the second one undoes the first.
- The light meets surface 1 of the patent twice. So it is in the table twice, as surface 3 and
  surface 9.
- The patent prints curvatures, not radii: 5.05744188235277E-03 (surface 1), 1.01290420358428E-02
  (surface 2), -1.36040070302022E-01 (surface 3). The radii here are 1 / curvature, with 12 digits.
- Coefficients that are printed as zero are left out.
- The design uses the light of four colors, 486.1, 546.1, 587.6 and 656.3 nm.
- The patent also gives an additional lens that makes the view of the outside straight. It is not in
  this file; its numbers are in [text.md](../text.md) (surface 4).
- Table 1 gives the display and the field of the first example. They fit this one too.
- US10416452B2 and US11300790B2 have the same tables.
- The patent prints a focal length of 15 mm. The numbers give 15.3 mm in y and 17.1 mm in x near the
  axis. So 15 mm is a round number, and it is not in the table of the expected results.

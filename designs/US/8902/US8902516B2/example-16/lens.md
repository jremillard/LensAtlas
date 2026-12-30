# Miniature camera lens, 6 elements, 1.31 mm, f/2.0

- lens: US8902516B2/example-16
- source: US8902516B2
- example: Example 16, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.31
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 1.31 mm at f/2.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table. The text says that the full field of all examples is about 187
  to 213 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7533 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.3303 | 2.57437 | air |  |
| 3 | -6.0784 | 1.10069 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.8968 | 1.00457 | air | asphere |
| 5 | 2.8661 | 2.86877 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 18.5046 | 0.26287 | air | asphere |
| 7 | infinity | 0.3002 | air | stop |
| 8 | 5.4023 | 2.61305 | 1.618 / 63.3 | element 4 |
| 9 | -2.8661 | 0.2 | air |  |
| 10 | -11.1783 | 0.8 | 1.6336 / 23.6 | element 5, asphere |
| 11 | 3.6728 | 0.15 | air | asphere |
| 12 | 4.1487 | 2.37759 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.2022 | 1.45 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.59871 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.6657033E-02 | -1.1693465E-03 | -1.0696269E-03 | -2.1402853E-04 | -1.8362935E-05 | 3.7072483E-06 | 2.2919507E-06 |
| 4 | -1.0 | 3.8072568E-02 | -2.3112886E-02 | 1.7887996E-02 | 7.1533657E-03 | -3.4055181E-04 | -1.1962724E-03 | -6.0106857E-04 |
| 5 | -1.0 | -1.1974054E-02 | 1.5962746E-02 | 2.4764019E-03 | 1.5499029E-03 | 4.6728857E-04 | -3.1431346E-04 | -2.666233E-04 |
| 6 | -1.0 | -2.4909692E-03 | 2.0610524E-02 | -4.5992208E-03 | -1.5270179E-02 | 1.7786778E-02 | 1.9760912E-02 | -4.0411666E-03 |
| 10 | 0 | -8.0725986E-03 | -1.1831671E-02 | 8.1539058E-04 | 2.0518478E-04 | -1.8443362E-04 | -8.3541204E-05 | 2.4485575E-05 |
| 11 | 0 | -1.4837526E-02 | -1.8995953E-03 | -7.7828305E-04 | 1.4135008E-05 | 5.7851345E-05 | 1.4053162E-05 | -2.164886E-06 |
| 12 | -1.0 | 8.2105919E-03 | -7.9168456E-03 | 3.7999098E-04 | 3.1885879E-04 | 5.7961484E-05 | 4.7033433E-06 | 2.052679E-07 |
| 13 | -1.0 | 8.9302603E-03 | 1.5224564E-02 | -2.8235937E-03 | -9.3350545E-04 | 3.3434863E-05 | 1.0792124E-04 | 3.7305926E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 7.3540686E-07 | 1.6082904E-07 | 1.7840356E-08 | -5.7442838E-09 | -3.7072607E-09 | -1.2231102E-09 | -2.0449764E-10 |
| 4 | -1.9787773E-04 | -3.4109616E-05 | 1.0485822E-05 | 1.3957976E-05 | 8.252563E-08 | 3.2415168E-06 | 7.0349302E-07 |
| 5 | -5.6285323E-05 | 2.9468305E-05 | 2.2993164E-05 | 6.3077195E-08 | -1.2538044E-06 | -2.2344046E-06 | -1.1657029E-06 |
| 6 | -2.188525E-02 | -1.7431835E-02 | 1.4852625E-02 | -1.6813019E-02 | 8.5484969E-02 | -7.3322171E-02 | -3.3300632E-02 |
| 10 | 3.8479657E-05 | 9.7995834E-06 | -1.909166E-05 | 0 | 0 | 0 | 0 |
| 11 | -2.1189145E-06 | -9.2687142E-07 | -5.9359664E-07 | 0 | 0 | 0 | 0 |
| 12 | 2.1351975E-07 | 6.7858798E-09 | -1.1509747E-07 | -1.4222116E-07 | -7.426997E-08 | -2.1355037E-08 | 1.8946094E-09 |
| 13 | 6.5004409E-06 | -1.6080304E-06 | -1.4532413E-06 | -5.3485351E-07 | -5.6687041E-08 | 6.2037917E-08 | 5.9265913E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.9397425E-11 | 4.0633566E-11 | 6.3533702E-12 | -2.5429409E-12 |
| 4 | -1.946756E-07 | -2.9079628E-07 | -1.402174E-07 | 4.1144932E-08 |
| 5 | -7.9426355E-08 | 2.6701232E-07 | 2.1639629E-07 | -8.3019456E-08 |
| 6 | 1.1977025E-01 | -1.1097353E-01 | 4.0617885E-02 | -2.8915634E-03 |
| 12 | 7.9489272E-09 | 3.7856274E-09 | -4.2847331E-10 | -4.6756867E-10 |
| 13 | -2.3314872E-08 | 9.957695E-09 | -5.7677101E-09 | 1.0174086E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.31 | mm | 0.006 | printed | lens table of Example 16 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.54 | mm | 0.0603 | printed | lens table of Example 16 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.58 | mm | 0.0206 | printed | lens table of Example 16 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.27 | mm | 0.0342 | printed | lens table of Example 16 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.2 | mm | 0.051 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful:** the light spot stays about 0.03 mm on the axis at F/2.0; the sister examples have
  0.005 to 0.02 mm. More aspheric terms may be misprinted: A14 of surface 4 and A13 of surface 5 are
  100 times smaller than in the sister examples (little effect, left as printed).
- Misprint corrected: A18 of surface 13 is 9.957695E-09, the patent text has 9.957695E-08. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- Misprint corrected: A4 of surface 4 is -2.3112886E-02, the patent text has -2.3112886E-03. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

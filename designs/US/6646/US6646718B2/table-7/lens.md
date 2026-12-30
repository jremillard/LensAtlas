# Lithography lens for 193 nm, NA 0.9, table 7

- lens: US6646718B2/table-7
- source: US6646718B2
- example: Table 7, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.9
- wavelength_um: 0.193304
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 193 nm, by Carl Zeiss,
from the patent "Projection objective having adjacently mounted aspheric lens surfaces". Pairs of
aspheric surfaces face each other, which allows a high numerical aperture at a short length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32.98900736 from surface 1, in a medium 0.999982.
- Stop: surface 44.
- Numerical aperture at the object 0.225.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.050119724 | 0.999982 |  |
| 2 | 1292.577885893 | 17.083079028 | 1.56028895 | asphere |
| 3 | -320.912994055 | 6.356545111 | 0.999712 |  |
| 4 | -222.076099367 | 9.996105426 | 1.56028895 |  |
| 5 | -173.186007383 | 14.918724377 | 0.999712 |  |
| 6 | -465.289541055 | 12.849128877 | 1.56028895 |  |
| 7 | -190.575077708 | 24.82554414 | 0.999712 |  |
| 8 | -88.00386994 | 9.27815832 | 1.56028895 |  |
| 9 | -80.342454766 | 3.110021891 | 0.999712 | asphere |
| 10 | -104.692897461 | 6.18543888 | 1.56028895 | asphere |
| 11 | 687.929853355 | 8.052826671 | 0.999712 |  |
| 12 | -4211.039282601 | 6.18543888 | 1.56028895 |  |
| 13 | 191.063416206 | 42.178241931 | 0.999712 |  |
| 14 | -115.620656932 | 6.18543888 | 1.56028895 |  |
| 15 | 10919.60881217 | 23.544585745 | 0.999712 | asphere |
| 16 | -462.245785462 | 36.857934334 | 1.56028895 |  |
| 17 | -166.710127403 | 0.922637637 | 0.999712 |  |
| 18 | -2362.175430424 | 61.803635845 | 1.56028895 | asphere |
| 19 | -209.701792909 | 1.020714627 | 0.999712 |  |
| 20 | -389.602200799 | 25.772662 | 1.56028895 |  |
| 21 | -307.008965979 | 0.721634536 | 0.999712 |  |
| 22 | 629.229001456 | 46.511934207 | 1.56028895 |  |
| 23 | -859.36967909 | 24.151857437 | 0.999712 |  |
| 24 | -877.205712077 | 30.754166393 | 1.56028895 |  |
| 25 | -357.572652646 | 4.953800031 | 0.999712 |  |
| 26 | 168.11151294 | 68.382989629 | 1.56028895 |  |
| 27 | infinity | 0 | 0.999712 |  |
| 28 | infinity | 8.24725184 | 1.56028895 |  |
| 29 | 149.6728761 | 23.428435757 | 0.999712 | asphere |
| 30 | 167.316121704 | 0 | 1.56028895 |  |
| 31 | 167.316121704 | 46.368104843 | 0.999712 |  |
| 32 | -276.01495557 | 6.18543888 | 1.56028895 |  |
| 33 | 122.03248864 | 68.057116286 | 0.999712 | asphere |
| 34 | -131.02692644 | 6.18543888 | 1.56028895 |  |
| 35 | 1443.44237928 | 24.936997937 | 0.999712 |  |
| 36 | -570.720178737 | 31.985422479 | 1.56028895 |  |
| 37 | -251.966065824 | 0.742435413 | 0.999712 |  |
| 38 | -792.022948046 | 31.395737994 | 1.56028895 |  |
| 39 | -284.699402375 | 0.732480789 | 0.999712 |  |
| 40 | -1399.942577177 | 28.528105133 | 1.56028895 |  |
| 41 | -405.074653331 | 0.721634536 | 0.999712 |  |
| 42 | 969.181518515 | 52.876050649 | 1.56028895 |  |
| 43 | -498.113891823 | 15.4635972 | 0.999712 |  |
| 44 | infinity | -10.3090648 | 0.999712 | stop |
| 45 | 369.912797108 | 22.457291722 | 1.56028895 | asphere |
| 46 | 546.240476474 | 0.759815621 | 0.999712 |  |
| 47 | 435.783427872 | 59.712335014 | 1.56028895 |  |
| 48 | -757.138748183 | 38.604277894 | 0.999712 |  |
| 49 | -268.662949002 | 15.4635972 | 1.56028895 |  |
| 50 | -299.983850179 | 20.130367113 | 0.999712 | asphere |
| 51 | -232.880394011 | 19.892839003 | 1.56028895 | asphere |
| 52 | -238.077482924 | 0.721634536 | 0.999712 |  |
| 53 | 238.488298578 | 23.631362631 | 1.56028895 |  |
| 54 | 378.766536032 | 0.721634536 | 0.999712 |  |
| 55 | 136.105324171 | 29.608483074 | 1.56028895 |  |
| 56 | 205.107042559 | 0.785819222 | 0.999712 |  |
| 57 | 143.303538802 | 37.757018324 | 1.56028895 |  |
| 58 | 1247.979376087 | 8.449273703 | 0.999712 | asphere |
| 59 | infinity | 26.717587971 | 1.50143563 |  |
| 60 | infinity | 5.1545324 | 0.999982 |  |
| 61 | infinity | 25.772662 | 1.50143563 |  |
| 62 | infinity | 10.3090648 | 0.999982 |  |

The number in the material column is the index at 193.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.70377274E-08 | 6.84099199E-13 | 1.05733405E-16 | 3.37349453E-20 | -7.15705547E-24 | 5.09786203E-28 | -6.46970874E-33 |
| 9 | -1.361 | -2.19369509E-07 | 7.67800088E-12 | -6.07796875E-15 | 7.90645856E-19 | -9.111125E-23 | 5.68885354E-27 | -4.26463481E-31 |
| 10 | -1.206 | 8.09444891E-08 | 4.80824558E-12 | -4.20373603E-15 | 5.60648644E-19 | -4.5152033E-23 | 1.54505188E-27 | 5.00741161E-32 |
| 15 | 0 | 7.63455153E-08 | -8.56292259E-12 | 3.01669569E-16 | 9.61573017E-21 | -2.67588216E-24 | 2.05728418E-28 | -6.45595651E-33 |
| 18 | 0 | 3.23214391E-09 | -1.67326019E-13 | -4.26702152E-19 | -5.66712884E-23 | -1.24256704E-28 | 1.64124726E-31 | -4.41379927E-36 |
| 29 | 0 | -1.63753926E-09 | 2.54837542E-13 | 8.79430055E-18 | 9.19127213E-22 | -7.01950932E-26 | 1.17918461E-29 | -8.74308763E-34 |
| 33 | 0 | -1.54725313E-08 | -4.26275476E-12 | -1.01484275E-16 | 8.37843426E-22 | -1.29202167E-24 | 1.71820044E-28 | -1.0533533E-32 |
| 45 | -0.0331 | 2.56540619E-11 | -6.98183157E-15 | 7.92101859E-21 | -5.85807569E-25 | 2.42288782E-28 | -5.79467899E-33 | 1.63689132E-37 |
| 50 | 0 | 8.90820785E-11 | -1.06772804E-14 | -1.68281363E-19 | 3.04828021E-23 | -1.01185483E-27 | 1.61617917E-32 | -2.40582729E-37 |
| 51 | 0 | -1.9775764E-10 | 2.05110497E-14 | 8.96864099E-19 | -9.85543257E-24 | -7.1299359E-28 | 1.30146671E-32 | -1.36102788E-37 |
| 58 | 0 | 2.55097376E-08 | 5.47467657E-13 | -1.43568713E-16 | 1.17677649E-20 | -5.95320448E-25 | 1.71763367E-29 | -1.94556007E-34 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.9. The one at the object is
  calculated with the magnification.
- Field: 10.5 mm x 26 mm on the wafer. Half the diagonal is 14.02 mm.
- Stop: the text puts the diaphragm in this group of lenses. The table does not mark it. Surface 44
  is the only plane there without glass, so it is taken.
- Some spaces are filled with helium or thin air, with an index a little below that of normal air.
  The material column gives the index.
- With NA 0.9 the path difference on the axis is 0.054 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Immersion lithography lens of one glass, 193 nm, 5:1, NA 1.3

- lens: US7187503B2/table-1
- source: US7187503B2
- example: Tables 1 and 2, Fig. 1 in text.md
- type: lithography, lenses
- elements: 38
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 1.3
- wavelength_um: 0.1932
- reading: AI

## Description

A lens by Carl Zeiss SMT for printing the finest structures of computer chips, from the patent
"Refractive projection objective for immersion lithography". It has only lenses, no mirrors, all of
fused silica, in five groups with one waist. A liquid fills the space between the last lens and the
wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 193.2 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 36.662040112 from surface 1.
- Stop: surface 31.
- Aperture: numerical aperture 1.3. It is printed for the side of the image.
- Field: object heights up to 56.08.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -323.460902261 | 8.038278274 | 1.56028890 | asphere |
| 2 | 267.816434208 | 13.482406462 | 1.00000300 |  |
| 3 | -731.733384848 | 8.004913961 | 1.56028890 | asphere |
| 4 | 280.978130617 | 20.306990261 | 1.00000300 |  |
| 5 | -319.980416314 | 62.121799936 | 1.56028890 | asphere |
| 6 | -153.901726749 | 1 | 1.00000300 |  |
| 7 | 783.449175169 | 42.497535358 | 1.56028890 | asphere |
| 8 | -243.461838569 | 1 | 1.00000300 |  |
| 9 | 179.227467379 | 39.125143879 | 1.56028890 |  |
| 10 | 480.906878341 | 1 | 1.00000300 | asphere |
| 11 | 118.324412188 | 69.486781697 | 1.56028890 |  |
| 12 | 73.058237095 | 42.380894116 | 1.00000300 |  |
| 13 | 804.799335653 | 8 | 1.56028890 |  |
| 14 | 104.005737015 | 44.110760436 | 1.00000300 | asphere |
| 15 | -98.848204915 | 8 | 1.56028890 |  |
| 16 | -182.72475326 | 33.646618163 | 1.00000300 |  |
| 17 | -76.124405725 | 8 | 1.56028890 |  |
| 18 | -1194.521750855 | 21.838763844 | 1.00000300 | asphere |
| 19 | -226.579410865 | 38.146641402 | 1.56028890 |  |
| 20 | -164.064155469 | 1 | 1.00000300 |  |
| 21 | -306.672815568 | 38.446849323 | 1.56028890 |  |
| 22 | -195.44490477 | 1 | 1.00000300 |  |
| 23 | -566.123511009 | 49.471751921 | 1.56028890 | asphere |
| 24 | -229.513378771 | 1 | 1.00000300 |  |
| 25 | 7198.266735077 | 28.157625168 | 1.56028890 |  |
| 26 | -1068.92946397 | 1 | 1.00000300 |  |
| 27 | 512.804453822 | 85.879726018 | 1.56028890 |  |
| 28 | -489.298237991 | 48.000806847 | 1.00000300 | asphere |
| 29 | -255.199113275 | 15.204316739 | 1.56028890 | asphere |
| 30 | -408.017115393 | 30.694150369 | 1.00000300 |  |
| 31 | infinity | -14.622598208 | 1.00000300 | plane of the diaphragm |
| 32 | 299.575126721 | 81.075589692 | 1.56028890 |  |
| 33 | 1234.064936323 | 1.043659212 | 1.00000300 | asphere |
| 34 | 211.382655255 | 76.486237035 | 1.56028890 |  |
| 35 | 945.579070441 | 1 | 1.00000300 | asphere |
| 36 | 124.953815758 | 49.441802491 | 1.56028890 |  |
| 37 | 254.183893856 | 1 | 1.00000300 | asphere |
| 38 | 99.33310128 | 76.128099196 | 1.56028890 |  |
| 39 | infinity | 1.998587231 | 1.43500000 | immersion liquid |

Materials are given by index: fused silica, purge gas (nitrogen) and the immersion liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.71267043E-07 | -8.82594301E-11 | 1.18826876E-14 | -2.87728419E-18 | 5.55321666E-22 | -5.49582739E-26 | 2.43863873E-30 |
| 3 | 0 | -1.65739114E-07 | 6.91478272E-11 | -4.56133228E-15 | 9.52019198E-19 | -2.66949578E-22 | 2.63539717E-26 | -8.78182245E-31 |
| 5 | 0 | 1.51725747E-07 | -5.69441977E-12 | -8.06484964E-16 | 1.60003519E-19 | 5.82581254E-24 | -2.81650392E-27 | 1.89184398E-31 |
| 7 | 0 | -4.51804621E-08 | 1.05687249E-12 | 9.68348619E-17 | -7.84284075E-21 | 2.06431753E-25 | 5.48912115E-30 | -3.85059319E-34 |
| 10 | 0 | -9.65366426E-09 | 1.22772701E-14 | 1.42388685E-16 | -1.03892528E-20 | 3.18282087E-25 | 3.28954553E-31 | -2.40623653E-34 |
| 14 | 0 | -2.15298945E-07 | -7.26837025E-12 | -2.19233406E-15 | 1.90729935E-19 | -1.43595848E-22 | 2.93973219E-26 | -3.94266384E-30 |
| 18 | 0 | -3.57912507E-11 | -4.12582474E-12 | 3.73943565E-16 | -2.5792106E-20 | 9.61326142E-25 | -9.58283316E-30 | -4.19939024E-34 |
| 23 | 0 | -6.48378589E-09 | -4.30629472E-15 | -1.253312E-18 | -2.56831146E-23 | -2.09613588E-27 | 2.60560345E-32 | -1.0517027E-36 |
| 28 | 0 | -4.78746317E-10 | 5.39031101E-14 | -3.6853915E-19 | -5.18299349E-24 | -1.94271919E-28 | 3.54630998E-33 | 1.03993691E-38 |
| 29 | 0 | -7.11087855E-11 | 6.70292603E-14 | -3.38818049E-19 | 1.48875707E-23 | -5.61629567E-28 | 1.60959953E-32 | -8.03319076E-38 |
| 33 | 0 | -4.75159499E-09 | 4.88790782E-14 | -1.66792427E-18 | 4.52942489E-23 | -7.44726495E-28 | 6.99564479E-33 | -2.86675157E-38 |
| 35 | 0 | -3.68190267E-09 | 2.93519295E-13 | -2.99249062E-18 | 2.71670797E-23 | -7.89821541E-28 | 2.20097667E-32 | -5.95782128E-38 |
| 37 | 0 | 5.16064461E-08 | 9.956736E-13 | 2.62156131E-17 | 2.76881057E-21 | 1.68223005E-25 | -1.3868476E-29 | 1.4226216E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.2 |  | 0.0002 | printed | text |
| bf | paraxial image distance from the last surface |  | 1.998587231 | mm | 0.004 | printed | Table 1 |
| f_image | focal length, times the index 1.435 of the immersion liquid |  | 211 | mm | 0.6 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: C3 of surface 37 (the term with r^8) is printed 2.82156131E-17 and taken as
  2.62156131E-17, as the sister patent US7408716B2 with the same table prints it. With it the light
  on the axis meets within 0.02 waves up to NA 1.3, with the other number only within 14 waves.
- The numerical aperture at the wafer is 1.3: the sine of the last angle in Table 5 is 0.906 in a
  liquid of index 1.435.
- The light on the axis meets within a tenth of a wave at full aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.3 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.2), and the patent gives the
  numerical aperture where the picture is.

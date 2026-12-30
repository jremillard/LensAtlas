# Projection lens with an image inside, 19 elements, 1 mm, f/1.6

- lens: US11067776B2/example-7
- source: US11067776B2
- example: Example 7, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 71
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 115.3237 from surface 1.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.0773 | 0.7981 | 1.53158 / 55.08 | asphere |
| 2 | -9.6739 | 2.3182 | air | asphere |
| 3 | 15.9055 | 0.3888 | 1.63854 / 55.38 |  |
| 4 | 4.5925 | 2.151 | air |  |
| 5 | 26.1283 | 0.2658 | 1.90366 / 31.31 |  |
| 6 | 3.8662 | 3.9062 | air |  |
| 7 | -8.0387 | 1.9341 | 1.48749 / 70.44 |  |
| 8 | -10.5748 | 3.7654 | air |  |
| 9 | -21.2471 | 2.0489 | 1.48749 / 70.44 |  |
| 10 | -7.0806 | 0.3159 | air |  |
| 11 | 12.9549 | 0.7933 | 1.84666 / 23.78 |  |
| 12 | 38.222 | 10.0745 | air |  |
| 13 | 10.1725 | 3.2179 | 1.58913 / 61.13 |  |
| 14 | -8.2269 | 0.3261 | 1.84666 / 23.78 |  |
| 15 | 6.5416 | 3.9865 | 1.497 / 81.61 |  |
| 16 | -8.8423 | 0.3121 | air |  |
| 17 | -8.2667 | 0.7934 | 1.51007 / 56.24 | asphere |
| 18 | -5.8088 | 11.3516 | air | asphere |
| 19 | 11.5902 | 2.2403 | 1.62041 / 60.29 |  |
| 20 | 38.0048 | 12.0946 | air |  |
| 21 | -6.4334 | 0.9709 | 1.51007 / 56.24 | asphere |
| 22 | -6.4757 | 2.0967 | air | asphere |
| 23 | 24.9189 | 1.7645 | 1.7725 / 49.60 |  |
| 24 | -20.0478 | 4.587 | air |  |
| 25 | -19.3698 | 1.2196 | 1.7725 / 49.60 |  |
| 26 | -5.5334 | 0.245 | 1.80518 / 25.46 |  |
| 27 | -10.4207 | 2.9737 | air |  |
| 28 | infinity | 1.0346 | air | stop |
| 29 | -3.9627 | 0.2176 | 1.80518 / 25.46 |  |
| 30 | 10.235 | 0.0076 | air |  |
| 31 | 10.5711 | 1.1026 | 1.58913 / 61.13 |  |
| 32 | -6.0135 | 2.2339 | air |  |
| 33 | -32.2935 | 1.5584 | 1.56883 / 56.36 |  |
| 34 | -5.9499 | 0.2013 | air |  |
| 35 | 10.8296 | 1.3298 | 1.80518 / 25.46 |  |
| 36 | -61.7627 | 2.041 | air |  |
| 37 | infinity | 7.3266 | 1.51633 / 64.14 | plane plate |
| 38 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.607389607 | 3.486953703977E-02 | 6.808603982643E-04 | -2.022622983602E-03 | 2.154647619611E-04 | 3.901293201291E-05 | -7.573002709352E-06 | -3.559369484138E-07 | 1.391265451958E-07 | -8.805042772146E-10 | -1.465199470892E-09 | 5.045958511921E-11 | 9.025857872471E-12 | -4.782125743885E-13 | -2.99693830314E-14 | 2.065569251035E-15 | 3.700471974837E-17 | -3.56264880324E-18 | 2.351118693869E-20 |
| 2 | -5.992156681 | 4.433790715466E-02 | -1.772178157558E-02 | 1.03365588126E-02 | -4.029145686598E-03 | 7.336714038734E-04 | -2.547458880403E-05 | -1.03706391504E-05 | 1.256985879782E-06 | -3.782053605947E-08 | 9.439022332463E-09 | -1.146950102376E-09 | -1.486437767948E-10 | 7.532654748218E-12 | 6.146791196128E-12 | -9.687661854875E-13 | 5.724567410081E-14 | -1.27133978418E-15 | 1.675016340403E-18 |
| 17 | -5.775661094 | 0 | 1.439657968921E-03 | -1.017701659569E-03 | 1.218424396475E-03 | -3.940537677429E-04 | -1.328346691107E-04 | 1.125437274764E-04 | -1.31505234326E-05 | -9.601704261436E-06 | 3.198520155548E-06 | 1.449727701628E-07 | -2.097297836969E-07 | 2.055217545471E-08 | 5.172779251881E-09 | -1.063049151607E-09 | -9.920550729399E-12 | 1.51411211566E-11 | -9.504199262138E-13 |
| 18 | -1.561815797 | 0 | 8.737102689118E-04 | 2.359173894315E-03 | -8.303909153596E-04 | -1.133999075062E-04 | 1.550142406255E-04 | -2.817055617452E-05 | -1.077808243721E-05 | 4.162471013095E-06 | 2.169227132115E-07 | -2.434485903166E-07 | 1.00793776282E-08 | 7.314617059425E-09 | -6.402137577706E-10 | -1.11553883058E-10 | 1.292950625896E-11 | 6.842833809097E-13 | -9.29878066659E-14 |
| 21 | -1.6871e-05 | 0 | 2.226717915347E-03 | -1.715992864799E-04 | -1.890332587963E-04 | 1.878124255662E-04 | -6.355772220541E-06 | -3.048077411383E-05 | 4.164997761991E-06 | 2.411821692885E-06 | -4.379715966438E-07 | -1.092722985495E-07 | 2.281576980658E-08 | 2.887969179565E-09 | -6.587223533353E-10 | -4.141801044381E-11 | 1.008635500691E-11 | 2.489700445376E-13 | -6.401102071269E-14 |
| 22 | -0.008115233 | 0 | 1.826805469954E-03 | 3.556535045874E-06 | -2.337012212416E-04 | 1.360796979729E-04 | 2.095877853821E-05 | -2.675645188104E-05 | 5.676698615223E-07 | 2.433322085449E-06 | -2.142302542595E-07 | -1.214359463371E-07 | 1.505653700331E-08 | 3.411252993529E-09 | -5.003703545799E-10 | -5.057147021036E-11 | 8.228550088256E-12 | 3.079399346652E-13 | -5.389326677802E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.

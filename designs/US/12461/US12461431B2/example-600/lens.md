# Miniature camera lens, 6 elements, 12 mm, f/1.8

- lens: US12461431B2/example-600
- source: US12461431B2
- example: Example 600, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.8
- half_field_deg: 24.32
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 6
elements and 12 aspheric surfaces. The focal length is 12 mm at f/1.8, with a half field of 24.32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.944 | 0.844 | 1.67 / 55.1 | element 1, asphere |
| 2 | 3.687 | 0.256 | air | asphere |
| 3 | 3.707 | 1.786 | 1.59 / 61.1 | element 2, asphere |
| 4 | -61.762 | 0.098 | air | asphere |
| 5 | -5.679 | 0.412 | 1.64 / 23.5 | element 3, asphere |
| 6 | 18.276 | 1.042 | air | asphere |
| 7 | 5.675 | 0.949 | 1.68 / 18.2 | element 4, asphere |
| 8 | 10.899 | 1.099 | air | asphere |
| 9 | 149.742 | 0.368 | 1.68 / 18.2 | element 5, asphere |
| 10 | 80.868 | 0.639 | air | asphere |
| 11 | 4.656 | 0.564 | 1.61 / 25.9 | element 6, asphere |
| 12 | 3.603 | 2.337 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 14 | infinity | 1.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.496533435713E-04 | -1.702139987186E-03 | 6.440677549565E-04 | -1.524248939321E-04 | 2.118916781297E-05 | -1.722695416765E-06 | 7.39511805471E-08 | -1.287338246639E-09 | 0 | 0 |
| 2 | 0 | -6.043395536605E-03 | -5.91645855644E-03 | 2.245443232828E-03 | -5.023868600581E-04 | 7.425235104811E-05 | -6.706325281709E-06 | 3.252511970681E-07 | -6.473978478221E-09 | 0 | 0 |
| 3 | 0 | -6.285373785568E-03 | -5.355975820346E-03 | 1.560635613523E-03 | -2.48023222306E-04 | 3.191821768484E-05 | -3.037176434808E-06 | 1.687038954567E-07 | -4.012598957747E-09 | 0 | 0 |
| 4 | 0 | -9.787753569194E-04 | -4.450825936433E-03 | 2.732181893486E-03 | -7.66761173728E-04 | 1.199112038029E-04 | -1.064539711966E-05 | 5.012590384178E-07 | -9.767083206174E-09 | 0 | 0 |
| 5 | 0 | 3.263708576972E-02 | -9.823983710029E-03 | 2.928791371907E-03 | -7.158633621726E-04 | 1.160368786246E-04 | -1.125540342744E-05 | 5.917377175204E-07 | -1.29949150797E-08 | 0 | 0 |
| 6 | 0 | 2.955248907729E-02 | -3.902998448293E-03 | -4.509794217851E-04 | 1.988876441689E-04 | -2.969201082157E-06 | -5.740270149193E-06 | 8.375848740886E-07 | -3.720025182967E-08 | 0 | 0 |
| 7 | 0 | -6.555915973228E-03 | 1.017386163132E-03 | 3.08544728401E-05 | -1.276716794489E-04 | 4.654147101516E-05 | -8.062858348937E-06 | 7.038527677304E-07 | -2.537765258653E-08 | 0 | 0 |
| 8 | 0 | -9.272377639531E-03 | 1.397740310891E-03 | -3.798366197277E-04 | 2.97174145643E-05 | 9.049777157676E-06 | -2.56711514555E-06 | 2.492882565879E-07 | -9.131066920445E-09 | 0 | 0 |
| 9 | 0 | -1.261005908014E-02 | 9.183313919106E-03 | -3.801052928599E-03 | 8.521199998139E-04 | -1.410709932706E-04 | 1.760607059123E-05 | -1.483962503264E-06 | 6.011440774818E-08 | 0 | 0 |
| 10 | 0 | -2.032798433337E-02 | 1.47016758731E-02 | -4.769125901305E-03 | 8.737796709849E-04 | -9.771649078385E-05 | 6.709664918472E-06 | -2.674176242051E-07 | 5.138255492897E-09 | 0 | 0 |
| 11 | 0 | -6.013505938075E-02 | 1.066856196983E-02 | 8.431400029626E-04 | -1.505049963862E-03 | 5.667040190449E-04 | -1.199250782645E-04 | 1.574466969253E-05 | -1.269903397028E-06 | 5.762063991025E-08 | -1.124376123845E-09 |
| 12 | 0 | -5.636769561804E-02 | 1.221022170987E-02 | -2.237060427249E-03 | 2.071873561145E-04 | 1.126307466727E-05 | -6.140084933836E-06 | 8.213550762012E-07 | -5.578190495274E-08 | 1.921216342085E-09 | -2.604295329252E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.18 | printed | lens table of Example 600 in text.md |
| f_e1 | focal length of element 1 |  | 269.157 | mm | 90.557 | printed | lens table of Example 600 in text.md |
| f_e2 | focal length of element 2 |  | 5.979 | mm | 0.299 | printed | lens table of Example 600 in text.md |
| f_e3 | focal length of element 3 |  | -6.682 | mm | 0.334 | printed | lens table of Example 600 in text.md |
| f_e4 | focal length of element 4 |  | 16.043 | mm | 0.802 | printed | lens table of Example 600 in text.md |
| f_e5 | focal length of element 5 |  | -256.457 | mm | 82.213 | printed | lens table of Example 600 in text.md |
| f_e6 | focal length of element 6 |  | -32.37 | mm | 1.619 | printed | lens table of Example 600 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
